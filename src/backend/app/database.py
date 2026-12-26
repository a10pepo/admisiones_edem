import os

import psycopg
from psycopg.rows import DictRow, dict_row

DATABASE_URL = os.environ["DATABASE_URL"]


def connect() -> psycopg.Connection[DictRow]:
    """Open a connection that returns rows as dictionaries."""
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)
