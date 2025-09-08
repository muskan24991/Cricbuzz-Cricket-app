# utils/db_connection.py
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()  # reads .env from project root

DB_URL = os.getenv("DB_URL", "sqlite:///cricbuzz.db")

_engine = None

def get_engine(echo: bool = False):
    global _engine
    if _engine is None:
        _engine = create_engine(DB_URL, echo=echo, future=True)
    return _engine

def run_query(sql: str, params: dict = None):
    """Run a SQL query and return results as list of dicts (or None)."""
    eng = get_engine()
    with eng.connect() as conn:
        result = conn.execute(text(sql), params or {})
        if result.returns_rows:
            return [dict(row) for row in result.mappings().all()]
        else:
            conn.commit()
            return None
def run_execute(sql: str, params: dict = None):
    """Run INSERT/UPDATE/DELETE statements (no return)."""
    eng = get_engine()
    with eng.begin() as conn:  # begin ensures commit/rollback
        conn.execute(text(sql), params or {})