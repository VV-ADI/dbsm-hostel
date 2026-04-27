import mysql.connector
from mysql.connector import pooling
import os

_pool = None

def _create_pool(database=None):
    from config import Config
    config = {
        'pool_name': 'hostel_pool',
        'pool_size': 5,
        'host': Config.MYSQL_HOST,
        'port': Config.MYSQL_PORT,
        'user': Config.MYSQL_USER,
        'password': Config.MYSQL_PASSWORD,
    }
    if database:
        config['database'] = database
    return pooling.MySQLConnectionPool(**config)


def get_pool():
    global _pool
    if _pool is None:
        _pool = _create_pool(database=None)
        # try connecting with database; if it doesn't exist yet, without it
        try:
            from config import Config
            _pool = _create_pool(database=Config.MYSQL_DATABASE)
        except Exception:
            pass
    return _pool


def reset_pool():
    """Reset connection pool (called after DB init so pool reconnects with the new DB)."""
    global _pool
    _pool = None
    from config import Config
    _pool = _create_pool(database=Config.MYSQL_DATABASE)


def execute_query(sql, params=None, fetch='all', commit=False):
    """
    Execute a SQL statement.
    fetch: 'all' | 'one' | None
    Returns fetched rows, last insert id, or None.
    """
    pool = get_pool()
    conn = pool.get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(sql, params or ())
        if commit:
            conn.commit()
            return cursor.lastrowid
        if fetch == 'all':
            return cursor.fetchall()
        if fetch == 'one':
            return cursor.fetchone()
        return None
    finally:
        cursor.close()
        conn.close()


def call_procedure(proc_name, args):
    """Call a stored procedure and return the (possibly modified) args tuple."""
    pool = get_pool()
    conn = pool.get_connection()
    cursor = conn.cursor()
    try:
        result_args = cursor.callproc(proc_name, args)
        conn.commit()
        return result_args
    finally:
        cursor.close()
        conn.close()


def init_database():
    """
    Initialize the database by running all SQL files in correct order.
    Connects without specifying a DB first, creates the DB, then runs files.
    """
    from config import Config

    # Step 1: connect without specifying the database to create it
    conn = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
    )
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{Config.MYSQL_DATABASE}`")
    cursor.execute(f"USE `{Config.MYSQL_DATABASE}`")
    conn.commit()
    cursor.close()
    conn.close()

    # Step 2: run SQL files in order using multi-statement connection
    base = os.path.join(os.path.dirname(__file__), '..', 'database')
    files = [
        'schema.sql',
        'views.sql',
        'procedures.sql',
        'triggers.sql',
        'seed_rooms.sql',
        'seed_admin.sql',
        'seed.sql',
    ]

    # Use multi_statements=True for procedure/trigger files that have compound statements
    conn = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE,
    )
    cursor = conn.cursor()

    for fname in files:
        fpath = os.path.join(base, fname)
        if not os.path.exists(fpath):
            print(f"  [SKIP] {fname} — file not found")
            continue
        with open(fpath, 'r', encoding='utf-8') as f:
            sql_content = f.read()

        if fname in ('procedures.sql', 'triggers.sql'):
            # Compound statements (BEGIN...END) — run via mysql CLI subprocess
            import subprocess
            mysql_bin = r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe"
            if not os.path.exists(mysql_bin):
                mysql_bin = "mysql"
            try:
                with open(fpath, 'r', encoding='utf-8') as f2:
                    sql_data = f2.read()
                result = subprocess.run(
                    [mysql_bin,
                     f'--user={Config.MYSQL_USER}',
                     f'--password={Config.MYSQL_PASSWORD}',
                     Config.MYSQL_DATABASE],
                    input=sql_data.encode('utf-8'),
                    capture_output=True, timeout=30
                )
                stderr_msg = result.stderr.decode('utf-8', errors='replace')
                # Only warn on real errors (not the password warning)
                if result.returncode != 0:
                    print(f"  [WARN] {fname}: {stderr_msg.strip()[:300]}")
            except Exception as e:
                print(f"  [WARN] {fname} (subprocess): {e}")
        else:
            # Split on ; and execute each statement
            statements = [s.strip() for s in sql_content.split(';') if s.strip()]
            for stmt in statements:
                try:
                    cursor.execute(stmt)
                    conn.commit()
                except mysql.connector.Error as e:
                    if e.errno in (1050, 1304, 1360, 1061, 1630):  # already exists
                        pass
                    else:
                        print(f"  [WARN] {fname}: {e}")

        print(f"  [OK] {fname}")

    # Insert default admin with a real werkzeug hash (idempotent)
    from werkzeug.security import generate_password_hash
    admin_hash = generate_password_hash('admin123')
    try:
        cursor.execute(
            """INSERT INTO users (full_name, email, password_hash, role, gender, phone)
               VALUES (%s,%s,%s,'admin','other','9000000000')
               ON DUPLICATE KEY UPDATE full_name=full_name""",
            ('Hostel Warden', 'admin@hostel.com', admin_hash)
        )
        conn.commit()
        print("  [OK] Admin user seeded (admin@hostel.com / admin123)")
    except mysql.connector.Error as e:
        print(f"  [WARN] Admin seed: {e}")

    cursor.close()
    conn.close()

    # Step 3: reset pool so it connects to the newly created DB
    reset_pool()
    print("Database initialized successfully.")
