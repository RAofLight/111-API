from flask import Flask, jsonify, request
import sqlite3 

app = Flask(__name__) # Create an instance

DB_NAME = "online-store.db"

# Creating Tables
def init_db():
    connection = sqlite3.connect(DB_NAME) # Open the connection to the D.B. file named 'online-store.db' (Step 1)
    cursor = connection.cursor() # Creates a tool/cursor that lets you send commands(CREATE TABLE, SELECT, INSERT...) to the D.B. (Step 2)

# (Step 3)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS coupons(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        code TEXT NOT NULL UNIQUE,
        discount INTEGER NOT NULL                            
    ) 
""")


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        price NOT NULL,
        category TEXT NOT NULL,
        image TEXT NOT NULL
    )
""")

    connection.commit() # Save changes to the D.B. (Step 4)
    connection.close() # Close the connection to the D.B. (Step 5)

# ------ COUPONS -----

# POST http://127.0.0.1:5000/api/coupons
@app.post('/api/coupons')
def create_coupon():
    new_coupon = request.get_json()
    code = new_coupon["code"]
    discount = new_coupon["discount"]

    connection = sqlite3.connect(DB_NAME) # Open the connection to the D.B.
    cursor = connection.cursor() # Create the cursor/tool, insert SQL commands
    cursor.execute("""
        INSERT INTO coupons (code, discount)
        VALUES (?, ?)
        """, (code, discount) # Tuple # ? is syntax in sqlite3
    )
    connection.commit() # Save the changes to the D.B.
    connection.close() # Close the connection

    return jsonify({
        "success": True,
        "message": "Coupon created Successfully"
    }), 201



# ----- PRODUCTS ------

# POST http://127.0.0.1:5000/api/products
@app.post('/api/products')
def create_product():
    new_product = request.get_json()
    name = new_product["name"]
    price = new_product["price"]
    category = new_product["category"]
    image = new_product["image"]

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO products (name, price, category, image)
        VALUES (?, ?, ?, ?)
        """, (name, price, category, image)
    )
    connection.commit()
    connection.close()
    return jsonify({
        "success": True,
        "message": "Prodcut created Successfully"
    }), 201


init_db()    
app.run(debug=True) # Hot reload