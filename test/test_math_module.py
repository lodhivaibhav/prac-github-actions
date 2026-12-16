import os

import psycopg


def test_add():
    """a test for add final!!!"""
    result = 2 + 4
    assert result == 6


def test_sub():
    result = abs(2 - 4)
    assert result == 2


def test_mul():
    result = 2 * 2
    assert result == 4


def test_div():
    print("working on div test!!!")
    result = 4 // 2
    assert result == 2


# Database tests
def test_postgres_connection():
    database_url = os.environ["DATABASE_URL"]

    with psycopg.connect(database_url) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
            result = cur.fetchone()

    assert result == (1,)


def test_postgres_database_name():
    database_url = os.environ["DATABASE_URL"]

    with psycopg.connect(database_url) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT current_database()")
            result = cur.fetchone()

    assert result == ("test_db",)
