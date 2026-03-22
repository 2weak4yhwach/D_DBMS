import psycopg2


nodes = [
  {
        "name": "Manila Warehouse",
        "host": "192.168.88.133",
        "port": 5435,
        "dbname": "manila_werehouse",  
        "user": "ken2",
        "password": "pass2",
        "table": "orders"
    },
    {
        "name": "Pasig Warehouse",
        "host": "192.168.88.133",
        "port": 5434,
        "dbname": "pasig_werehouse", 
        "user": "ken1",
        "password": "pass1",
        "table": "orders"
    }
]


new_customer = {
    "fullName": "Rasman Abbas",          
    "phone": "09090763892",            
    "street_address": "Julsali House",
    "city": "Sibutu City",
    "region": "Visayas"
}


print(f"--- ADDING CUSTOMER: {new_customer['fullName']} ---\n")
 
for node in nodes:
    conn = None
    try:
        # 3. Connect to the database
        conn = psycopg2.connect(
            host=node["host"],
            port=node["port"],
            dbname=node["dbname"],
            user=node["user"],
            password=node["password"],
            connect_timeout=5
        )
        
        cur = conn.cursor()

        insert_query = """
            INSERT INTO customers (fullName, phone, street_address, city, region)
            VALUES (%s, %s, %s, %s, %s);
        """
        
        cur.execute(insert_query, (
            new_customer["fullName"],     
            new_customer["phone"],          
            new_customer["street_address"],
            new_customer["city"],           
            new_customer["region"]          
        ))
        conn.commit() 

        print(f"✅ Success! Added customer to {node['name']}")

    except Exception as e:
        print(f" Failed on {node['name']}: {e}")

    finally:
        if conn:
            conn.close()

print("\n--- DONE ---")