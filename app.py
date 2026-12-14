from contextlib import closing
from pathlib import Path
import sqlite3
import os
import requests
from flask import Flask, render_template, request, url_for, redirect
app = Flask(__name__)
DB_PATH = Path(__file__).resolve().with_name("betterskin.db")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/questionnaire", methods=["GET","POST"])
def questionnaire():
    if request.method=="GET":
        return render_template("questionnaire.html")
    skinType =request.form.get("skinType", "")
    concern = request.form.get("concern","")
    if not all([skinType,concern]):
        return render_template("questionnaire.html", error="Please fill out both fields."), 400
    if skinType == "dry":
        cleanser = "Gentle cleanser"
        moisturizer = "Hydrating moisturizer"
    elif skinType == "oily":
        cleanser = "Foaming cleanser"
        moisturizer = "Lightweight moisturizer"
    elif skinType == "combination":
        cleanser = "Gentle cleanser"
        moisturizer = "Gel moisturizer"
    else:
        cleanser = "Gentle cleanser"
        moisturizer = "Daily moisturizer"
    morning = [cleanser, moisturizer, "Sunscreen"]
    evening = [cleanser, moisturizer]
    if concern == "acne":
        evening.insert(1, "Acne Treatment")
    elif concern == "hyperpigmentation":
        evening.insert(1, "Vitamin C Serum")
    elif concern == "aging":
        evening.insert(1, "Retinol")
    db_uri = DB_PATH.as_uri() + "?mode=rw"
    with closing(sqlite3.connect(db_uri, uri=True)) as db:
        cursor = db.execute("""
            INSERT INTO routines (skin_type, skin_concern)
            VALUES (?,?)
        """, (skinType, concern))
        routine_id = cursor.lastrowid
        for i in range(len(morning)):
                    db.execute("""
                        INSERT INTO routine_items
                        (routine_id, step_name, time_of_day, step_number)
                        VALUES (?,?,?,?)
                    """, (routine_id, morning[i], "AM", i+1))
        for i in range(len(evening)):
            db.execute("""
                INSERT INTO routine_items
                (routine_id, step_name, time_of_day, step_number)
                VALUES (?,?,?,?)
            """, (routine_id, evening[i], "PM", i+1))
        db.commit()
    return redirect(url_for("saved_routine", routine_id=routine_id), code=303)

@app.route("/saved")
def saved():
    db_uri = DB_PATH.as_uri() + "?mode=ro"
    with closing(sqlite3.connect(db_uri, uri=True)) as db:
        db.row_factory = sqlite3.Row
        routines = db.execute("SELECT * FROM routines").fetchall()
    return render_template("saved.html", routines=routines)

@app.route("/routine/<int:routine_id>")
def saved_routine(routine_id):
    db_uri = DB_PATH.as_uri() + "?mode=ro"
    with closing(sqlite3.connect(db_uri,uri=True)) as db:
        db.row_factory = sqlite3.Row
        routine = db.execute("""
            SELECT *
            FROM routines
            WHERE routine_id = ?
        """, (routine_id,)).fetchone()
        if routine is None:
            return "Routine not found.", 404
        items = db.execute("""
            SELECT routine_items.*, products.product_name, products.brand
            FROM routine_items
            LEFT JOIN products
            ON routine_items.product_id = products.product_id
            WHERE routine_items.routine_id = ?
            ORDER BY time_of_day, step_number
        """, (routine_id,)).fetchall()
    return render_template("saved_routine.html", items=items, routine=routine)

@app.route("/products")
def products():
    api_key = os.environ.get("BEAUTY_API_KEY")
    category = request.args.get("category", "cleanser")
    routine_id = request.args.get("routine_id")
    item_id = request.args.get("item_id")
    url = "https://api.thebeautyapi.com/v1/products/search"
    try:
        response = requests.get(url, params={"q":category}, headers = {"x-api-key":api_key}, timeout=10)
        response.raise_for_status()
        data = response.json()
        products = data["results"][:20]
    except (requests.RequestException, ValueError, KeyError):
        return render_template("products.html", products=[], category=category, error="Products are currently unavailable.")
    return render_template("products.html", products=products, category=category, routine_id=routine_id, item_id=item_id)

@app.route("/add_product", methods=["POST"])
def add_product():
    routine_id = request.form.get("routine_id")
    item_id = request.form.get("item_id")
    product_name = request.form.get("product_name")
    brand = request.form.get("brand")
    category = request.form.get("category")
    if not all([routine_id, item_id, product_name, brand, category]):
        return "Missing product information",400
    db_uri = DB_PATH.as_uri() + "?mode=rw"
    with closing(sqlite3.connect(db_uri, uri=True)) as db:
        item = db.execute("""
            SELECT * FROM routine_items
            WHERE routine_id = ? and item_id = ?
        """, (routine_id, item_id)).fetchone()
        if item is None:
            return "Item in routine is not found.",404
        cursor = db.execute("""
            INSERT INTO products (product_name, brand, category)
            VALUES(?,?,?)
        """, (product_name, brand, category))
        product_id = cursor.lastrowid
        db.execute("""
            UPDATE routine_items
            SET product_id = ?
            WHERE item_id = ? AND routine_id = ?
        """, (product_id, item_id, routine_id))
        db.commit()
        return redirect(url_for("saved_routine", routine_id=routine_id), code=303)
    
@app.route("/remove_product", methods=["POST"])
def remove_product():
    routine_id = request.form.get("routine_id")
    item_id = request.form.get("item_id")
    if not all ([routine_id, item_id]):
        return "Missing routine information.",400
    db_uri = DB_PATH.as_uri() + "?mode=rw"
    with closing(sqlite3.connect(db_uri, uri=True)) as db:
        db.execute("""
            UPDATE routine_items
            SET product_id = NULL
            WHERE item_id = ? AND routine_id = ?
        """, (item_id, routine_id))
        db.commit()
    return redirect(url_for("saved_routine", routine_id=routine_id),code=303)
                  
if __name__ == "__main__":
    app.run(debug=True)