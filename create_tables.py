# create_tables.py
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String

# Connect to SQLite DB (this will create cricbuzz.db if it doesn’t exist yet)
engine = create_engine("sqlite:///cricbuzz.db")
meta = MetaData()

# Define the scorecard table schema
scorecard = Table(
    'scorecard', meta,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('player', String),
    Column('runs', Integer),
    Column('balls', Integer),
    Column('match_id', Integer),
)

# Actually create the table(s) in the database
meta.create_all(engine)

print("✅ Tables created successfully!")
