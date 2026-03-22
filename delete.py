import psycopg2

nodes = [
    {
        "name": "Manila Branch",
        "host": "10.202.231.130",
        "port": 5435,
        "dbname": "manila_werehouse",
        "user": "ken2",
        "password": "pass2",
        "table": "orders"
    },
    {
        "name": "Pasig Branch",
        "host": "10.202.231.130",
        "port": 5434,
        "dbname": "pasig_werehouse",
        "user": "ken1",
        "password": "pass1",
        "table": "orders"
    }
]


target_order_id = 999

for node in nodes:
    conn = None
    try:
        conn = psycopg2.connect(
            host=node["host"],
            port=node["port"],
            dbname=node["dbname"],
            user=node["user"],
            password=node["password"],
            connect_timeout=5
        )

        cur = conn.cursor()

        query = f"""
            DELETE FROM {node['table']}
            WHERE order_id = %s
        """
        
        cur.execute(query, (target_order_id,))
        
    
        conn.commit()
        
        row_count = cur.rowcount
        print(f"🗑️ Delete on {node['name']}: {row_count} row(s) removed.")

    except Exception as e:
        if conn:
            conn.rollback()
        print(f"❌ Failed to delete from {node['name']}: {e}")

    finally:
        if conn:
            conn.close()