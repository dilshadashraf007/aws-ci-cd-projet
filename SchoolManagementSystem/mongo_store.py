"""MongoDB is the permanent database. SQLite (instance/cache.db) is only a
working copy for the SQLAlchemy queries and is rebuilt from MongoDB at startup.
Run ONE app process at a time; restart after editing data directly in Atlas."""
import os
from pathlib import Path
from pymongo import MongoClient, ASCENDING
from sqlalchemy import create_engine, event, inspect, select
from sqlalchemy.orm import Session
from models import db

mongo = None


def _indexes(table):
    cols = [[c.name] for c in table.columns if c.unique]
    cols += [[c.name for c in u.columns] for u in table.constraints
             if u.__class__.__name__ == "UniqueConstraint" and len(u.columns) > 1]
    for names in cols:
        opts = {"unique": True}
        if len(names) == 1 and table.c[names[0]].nullable:
            opts["partialFilterExpression"] = {names[0]: {"$type": "string"}}
        mongo[table.name].create_index([(n, ASCENDING) for n in names], **opts)


def _seed(app):
    """First run only: create collections and copy instance/school.db into MongoDB."""
    old = Path(app.instance_path) / "school.db"
    engine = create_engine(f"sqlite:///{old}") if old.exists() else None
    existing = set(mongo.list_collection_names())
    for table in db.metadata.sorted_tables:
        if table.name not in existing:
            mongo.create_collection(table.name)
        _indexes(table)
        if engine and inspect(engine).has_table(table.name):
            with engine.connect() as conn:
                for row in conn.execute(select(table)).mappings():
                    doc = dict(row)
                    mongo[table.name].replace_one({"_id": doc["id"]}, {"_id": doc["id"], **doc}, upsert=True)
    mongo["_meta"].replace_one({"_id": "seed"}, {"_id": "seed", "done": True}, upsert=True)


def _load_cache():
    with db.engine.begin() as conn:
        for table in reversed(db.metadata.sorted_tables):
            conn.execute(table.delete())
        for table in db.metadata.sorted_tables:
            rows = [{c.name: d.get(c.name) for c in table.columns} for d in mongo[table.name].find()]
            if rows:
                conn.execute(table.insert(), rows)


@event.listens_for(Session, "after_flush")
def _collect(session, ctx):
    changes = session.info.setdefault("changes", {})
    for obj in list(session.new) + list(session.dirty):
        doc = {c.name: getattr(obj, c.key) for c in obj.__table__.columns}
        changes[(obj.__table__.name, obj.id)] = doc
    for obj in session.deleted:
        changes[(obj.__table__.name, obj.id)] = None


@event.listens_for(Session, "after_commit")
def _write(session):
    for (name, key), doc in session.info.pop("changes", {}).items():
        if doc is None:
            mongo[name].delete_one({"_id": key})
        else:
            mongo[name].replace_one({"_id": key}, {"_id": key, **doc}, upsert=True)


@event.listens_for(Session, "after_rollback")
def _discard(session):
    session.info.pop("changes", None)


def init_mongo(app):
    global mongo
    uri = app.config["MONGODB_URI"]
    if not uri:
        raise SystemExit("MONGODB_URI is missing. Add it to the .env file.")
    client = MongoClient(uri, serverSelectionTimeoutMS=10000)
    client.admin.command("ping")
    mongo = client[app.config["MONGODB_DB"]]
    with app.app_context():
        db.create_all()
        if not mongo["_meta"].find_one({"_id": "seed"}):
            _seed(app)
        _load_cache()
