from flask import Flask, render_template, jsonify, request
import json
from datetime import datetime
import random

app = Flask(__name__)

# Sample data - products with various attributes
sample_data = [
    {"id": 1, "name": "Smartphone", "category": "Electronics", "price": 599, "rating": 4.5, "stock": 25, "brand": "TechCorp"},
    {"id": 2, "name": "Laptop", "category": "Electronics", "price": 1299, "rating": 4.7, "stock": 15, "brand": "ProTech"},
    {"id": 3, "name": "Coffee Maker", "category": "Appliances", "price": 89, "rating": 4.2, "stock": 40, "brand": "BrewMaster"},
    {"id": 4, "name": "Running Shoes", "category": "Sports", "price": 120, "rating": 4.6, "stock": 30, "brand": "SportMax"},
    {"id": 5, "name": "Headphones", "category": "Electronics", "price": 199, "rating": 4.4, "stock": 50, "brand": "SoundWave"},
    {"id": 6, "name": "Blender", "category": "Appliances", "price": 75, "rating": 4.1, "stock": 20, "brand": "MixPro"},
    {"id": 7, "name": "Yoga Mat", "category": "Sports", "price": 35, "rating": 4.3, "stock": 60, "brand": "FlexFit"},
    {"id": 8, "name": "Smart Watch", "category": "Electronics", "price": 299, "rating": 4.5, "stock": 35, "brand": "TimeTech"},
    {"id": 9, "name": "Toaster", "category": "Appliances", "price": 45, "rating": 4.0, "stock": 25, "brand": "ToastPerfect"},
    {"id": 10, "name": "Tennis Racket", "category": "Sports", "price": 150, "rating": 4.8, "stock": 18, "brand": "ProPlay"}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/products')
def get_products():
    # Get filter parameters from request
    category = request.args.get('category', '')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    min_rating = request.args.get('min_rating', type=float)
    brand = request.args.get('brand', '')
    
    # Filter data
    filtered_data = sample_data.copy()
    
    if category:
        filtered_data = [item for item in filtered_data if item['category'].lower() == category.lower()]
    
    if min_price is not None:
        filtered_data = [item for item in filtered_data if item['price'] >= min_price]
    
    if max_price is not None:
        filtered_data = [item for item in filtered_data if item['price'] <= max_price]
    
    if min_rating is not None:
        filtered_data = [item for item in filtered_data if item['rating'] >= min_rating]
    
    if brand:
        filtered_data = [item for item in filtered_data if brand.lower() in item['brand'].lower()]
    
    return jsonify({
        'products': filtered_data,
        'total': len(filtered_data),
        'filters': {
            'category': category,
            'min_price': min_price,
            'max_price': max_price,
            'min_rating': min_rating,
            'brand': brand
        }
    })

@app.route('/api/categories')
def get_categories():
    categories = list(set(item['category'] for item in sample_data))
    return jsonify({'categories': categories})

@app.route('/api/brands')
def get_brands():
    brands = list(set(item['brand'] for item in sample_data))
    return jsonify({'brands': brands})

if __name__ == '__main__':
    app.run(debug=True)
