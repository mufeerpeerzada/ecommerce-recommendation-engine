import mysql.connector
 
db_connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ecommerce_recommendation"
)
 
cursor = db_connection.cursor()
 
def get_recommendations_below(user_style, price_limit):
    query = """
        SELECT product_name, category, price, aesthetic_tag
        FROM products
        WHERE aesthetic_tag = %s AND price <= %s
        ORDER BY price ASC
    """
    cursor.execute(query, (user_style, price_limit))
    results = cursor.fetchall()
    print(f"\n=== {user_style} (Under/Equal ${price_limit:.2f}) ===")
    if not results:
        print("No matching items found.")
    else:
        for index, row in enumerate(results, start=1):
            print(f"{index}. {row[0]} | Category: {row[1]} | Price: ${row[2]} | Tag: {row[3]}")
 
def get_recommendations_above(user_style, price_limit):
    query = """
        SELECT product_name, category, price, aesthetic_tag
        FROM products
        WHERE aesthetic_tag = %s AND price > %s
        ORDER BY price ASC
    """
    cursor.execute(query, (user_style, price_limit))
    results = cursor.fetchall()
    print(f"\n=== {user_style} (Above ${price_limit:.2f}) ===")
    if not results:
        print("No matching items found.")
    else:
        for index, row in enumerate(results, start=1):
            print(f"{index}. {row[0]} | Category: {row[1]} | Price: ${row[2]} | Tag: {row[3]}")
 
def get_user_recommendations(user_id, max_budget):
    cursor.execute("SELECT style_preference FROM users WHERE user_id = %s", (user_id,))
    user_row = cursor.fetchone()
 
    if not user_row:
        print(f"\n=== User {user_id} Recommendations ===")
        print("User not found.")
        return
 
    preferred_style = user_row[0]
 
    query = """
        SELECT p.product_name, p.category, p.price, p.aesthetic_tag
        FROM products p
        WHERE p.aesthetic_tag = %s
          AND p.price <= %s
          AND p.product_id NOT IN (
              SELECT product_id FROM interactions WHERE user_id = %s
          )
        ORDER BY p.price ASC
    """
    cursor.execute(query, (preferred_style, max_budget, user_id))
    results = cursor.fetchall()
 
    print(f"\n=== User {user_id} ({preferred_style}, Up to ${max_budget:.2f}) ===")
    if not results:
        print("No new matching items found.")
    else:
        for index, row in enumerate(results, start=1):
            print(f"{index}. {row[0]} | Category: {row[1]} | Price: ${row[2]} | Tag: {row[3]}")
 
get_recommendations_below('Streetwear', 50.00)
get_recommendations_below('Minimalist', 50.00)
get_recommendations_below('Vintage', 50.00)
 
get_recommendations_above('Streetwear', 50.00)
get_recommendations_above('Minimalist', 50.00)
get_recommendations_above('Vintage', 50.00)
 
get_user_recommendations(1, 80.00)
get_user_recommendations(2, 60.00)
 
cursor.close()
db_connection.close()