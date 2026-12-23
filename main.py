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


# DELETE /api/coupons/<> #Path Parameter
@app.delete('/api/coupons/<int:coupon_id>')
def delete_coupon_by_id(coupon_id):
    #logic here
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    # First, check whether the coupon exists before deleting
    cursor.execute("SELECT * FROM coupons WHERE id = ?", (coupon_id,))
    coupon_db = cursor.fetchone()

    if not coupon_db:
        return jsonify({
            "message": "Coupon Not Found"
        }), 404

    cursor.execute("DELETE FROM coupons WHERE id = ?", (coupon_id,)) 
    connection.commit()
    connection.close()

    return jsonify({
        "success": True,
        "message": "in progress..."
    }), 204


# PUT /api/coupons/<>
@app.put('/api/coupons/<int:coupon_id>')
def update_coupon_by_id(coupon_id):
    #logic here
    updated_coupon = request.get_json()
    code = updated_coupon["code"]
    discount = updated_coupon["discount"]

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    # First, check whether the coupon exists before updating
    cursor.execute("SELECT * FROM coupons WHERE id = ?", (coupon_id,))
    coupon_db = cursor.fetchone()

    if not coupon_db:
        return jsonify({
            "message": "Coupon Not Found"
        }), 404
    

# VALIDATION
    allowed_discounts = range(25, 90)
    if discount not in allowed_discounts:
        return jsonify({
            "success": False,
            "message": "Invalid Discount"
        }), 400
    

    cursor.execute("""
        UPDATE coupons 
        SET code=?, discount=?
        WHERE id=?""", (code, discount, coupon_id))
    connection.commit()
    connection.close()

    return jsonify({
        "success": True,
        "message": "Coupon Updated Successfully"
    }), 200


# GET /api/coupons -> get all the coupons
@app.get('/api/coupons')
def get_coupons():
    # logic here
    connection = sqlite3.connect(DB_NAME)
    # Makes each row behave like a dictionary, SQLITE return rows as a tuple.
    # Allows columns to be retrieved bby name, row["code"]
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM coupons")
    coupons_db = cursor.fetchall() # fetchall, retrieves all rows from the result of the query

    coupons_list = []
    for coupon in coupons_db:
        coupons_list.append(dict(coupon)) # Transforms every SQLITE OBJ to a dictionary
    connection.close()

    return jsonify({
        "Message": "Coupons Retrieved Successfully",
        "data": coupons_list
    }), 200


# GET /api/coupons/<> -> get a coupon by id
@app.get('/api/coupons/<int:coupon_id>')
def get_coupon_by_id(coupon_id):
    # logic here
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM coupons WHERE id = ?", (coupon_id,))
    coupon_db = cursor.fetchone()

    if not coupon_db:
        return jsonify({
            "message": "Coupon Not Found"
        }), 404

    coupon = dict(coupon_db)
    connection.close()

    return jsonify({
        "Message": "Coupon Retrieved Successfully",
        "data": coupon
    }), 200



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

# DELETE http://127.0.0.1:5000/api/products/<>
@app.delete('/api/products/<int:product_id>')
def delete_product_by_id(product_id):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
    connection.commit()
    connection.close()

    return jsonify({
        "success": True,
        "message": "Product deleted Successfully"
    }), 204


# PUT http://127.0.0.1:5000/api/products/<>
@app.put('/api/products/<int:product_id>')
def update_product_by_id(product_id):
    updated_product = request.get_json()
    name = updated_product["name"]
    price = updated_product["price"]
    category = updated_product["category"]
    image = updated_product["image"]

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute("""
        UPDATE products
        SET name=?, price=?, category=?, image=?
        WHERE id = ?""", (name, price, category, image, product_id))
    connection.commit()
    connection.close()

    return jsonify({
        "success": True,
        "message": "Prodcut Updated Successfully"
    }), 200


init_db()    
app.run(debug=True) # Hot reload