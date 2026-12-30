import os
from flask import Flask, render_template

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, '..', 'templates'),
    static_folder=os.path.join(BASE_DIR, '..', 'static')
)

# Book Covers
BIBLE_COVERS = [
    {
        "id": 1,
        "name": "Book Cover",
        "price": "$9.50",
        "category": "Book Covers",
        "image": "/static/images/hat.jpg",
        "specifications": [
            "AAAA",
            "PPPP",
            "10X10",
            "NA"
        ]
    },
    {
        "id": 2,
        "name": "Decorative Book Cover",
        "price": "$9.50",
        "category": "Book Covers",
        "image": "/static/images/hat.jpg",
        "specifications": [
            "AA",
            "PPLP",
            "9X10",
            "NA"
        ]
    }
]

# Rosary Pouches
ROSARY_POUCHES = [
    {
        "id": 3,
        "name": "Rosary Pouch",
        "price": "$9.99",
        "category": "Pouches",
        "image": "/static/images/hat.jpg",
        "specifications": [
            "Beginner-friendly Python tutorials",
            "NA",
            "4X5",
            "ABCD"
        ]
    }
]

# Figurines
FIGURINES = [
    {
        "id": 4,
        "name": "Figurine",
        "price": "$89.99",
        "category": "Figurines",
        "image": "/static/images/hat.jpg",
        "specifications": [
            "ABCD",
            "3X4",
            "PQRS",
            "NA"
        ]
    }
]


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/bible_covers')
def bible_covers():
    return render_template(
        'category.html',
        title="Bible Covers",
        products=BIBLE_COVERS
    )


@app.route('/rosary_pouch')
def rosary_pouch():
    return render_template(
        'category.html',
        title="Rosary Pouches",
        products=ROSARY_POUCHES
    )


@app.route('/figurines')
def figurines():
    return render_template(
        'category.html',
        title="Figurines",
        products=FIGURINES
    )


@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == '__main__':
    app.run(port=5000, debug=True)
