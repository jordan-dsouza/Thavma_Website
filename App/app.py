
import os
import csv
from flask import Flask, render_template

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

app = Flask(
    __name__,
    template_folder=os.path.join(PROJECT_DIR, 'templates'),
    static_folder=os.path.join(PROJECT_DIR, 'static')
)

CSV_FILE = os.path.join(PROJECT_DIR, 'data', 'products.csv')


def load_products():
    products = []

    with open(CSV_FILE, mode='r', encoding='utf-8-sig', newline='') as file:
        reader = csv.DictReader(file)

        for row in reader:
            product = {
                "id": int(row["ID"]),
                "name": row["Name"],
                "price": f"₹{row["Price"].strip()}",
                "category": row["Category"],
                "image": row["Image"],
                "image_url": (
                    f"/static/images/{row['Image'].replace(chr(92), '/')}"
                ),
                "specifications": [
                    spec.strip()
                    for spec in row["Specifications"].split(";")
                    if spec.strip()
                ]
            }

            products.append(product)

    return products


def get_products_by_category(category):
    products = load_products()

    return [
        product for product in products
        if product["category"].lower() == category.lower()
    ]


@app.route('/')
def home():
    products = load_products()
    return render_template('index.html', products=products)


@app.route('/bible_covers')
def bible_covers():
    return render_template(
        'category.html',
        title="Bible Covers",
        products=get_products_by_category("Bible Covers")
    )


@app.route('/rosary_pouch')
def rosary_pouch():
    return render_template(
        'category.html',
        title="Rosary Pouches",
        products=get_products_by_category("Rosary Pouches")
    )


@app.route('/figurines')
def figurines():
    return render_template(
        'category.html',
        title="Figurines",
        products=get_products_by_category("Figurines")
    )


@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == '__main__':
    app.run(port=5000)
