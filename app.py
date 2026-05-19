"""A deliberately vulnerable sample app, used to exercise SAST scanning."""

import os
import sqlite3


def get_user(user_id):
    """Look up a user by id.

    CWE-89: SQL injection — untrusted input is formatted straight into the query.
    """
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = '%s'" % user_id)
    return cursor.fetchone()


def ping_host(host):
    """Ping a host.

    CWE-78: OS command injection — untrusted input is concatenated into a shell command.
    """
    os.system("ping -c 1 " + host)
