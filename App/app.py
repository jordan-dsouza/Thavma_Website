#(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; 
# (& c:\Users\megha\Desktop\Thavma_Website\.new_venv\Scripts\Activate.ps1)

import os
from flask import Flask, render_template

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, '..', 'templates'),
    static_folder=os.path.join(BASE_DIR, '..', 'static')
)

# Mock DB of catalog products:
PRODUCTS = [
    {
        "id": 1, 
        "name": "Python Mastery Course", 
        "price": "$9.99", 
        "category": "Education", 
        "image": "/static/images/hat.jpg",
        "specifications": [
            "Beginner-friendly Python tutorials",
            "NA",
            "4X5",
            "ABCD"
        ]
    },

    {
        "id": 2, 
        "name": "Mechanical Keyboard", 
        "price": "$89.99", 
        "category": "Electronics", 
        "image": "/static/images/hat.jpg",
        "specifications": [
            "ABCD",
            "3X4",
            "PQRS",
            "NA"
        ]
    },

    {
        "id": 3, 
        "name": "Ergonomic Office Chair", 
        "price": "$149.50", 
        "category": "Furniture", 
        "image": "/static/images/hat.jpg",
        "specifications": [
            "ABCD",
            "PQRS",
            "10X10",
            "NA"
        ]
        },

    {
        "id": 4, 
        "name": "Bookmark", 
        "price": "$9.50", 
        "category": "Stationary", 
        "image": "/static/images/hat.jpg",
        "specifications": [
            "AAAA",
            "PPPP",
            "10X10",
            "NA"
        ]
        },

    {
        "id": 5, 
        "name": "Books", 
        "price": "$9.50", 
        "category": "Stationary", 
        "image": "/static/images/hat.jpg",
        "specifications": [
            "AA",
            "PPLP",
            "9X10",
            "NA"
        ]
        },

]

@app.route('/')
def home():
    # Renders the catalog layout and passes the product list
    return render_template('index.html', products=PRODUCTS)

@app.route('/bible_covers')
def bible_covers():
    return render_template('bible_covers.html')

@app.route('/rosary_pouch')
def rosary_pouch():
    return render_template('rosary_pouch.html')

@app.route('/figurines')
def figurines():
    return render_template('figurines.html')

@app.route('/about')
def about():
    # Renders the new about page
    return render_template('about.html')


if __name__ == '__main__':
    # Starts the local development server
    app.run(port=5000)