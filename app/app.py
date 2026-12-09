from flask import Flask, jsonify

app = Flask(__name__)

products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 55000,
        "category": "Electronics"
    },
    {
        "id": 2,
        "name": "Headphones",
        "price": 2000,
        "category": "Electronics"
    },
    {
        "id": 3,
        "name": "Smartwatch",
        "price": 3500,
        "category": "Accessories"
    },
    {
        "id": 4,
        "name": "Smartphone",
        "price": 20000,
        "category": "Electronics"
    }
]

cart = {}

orders =[]


@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to DevOps Company Project",
        "status": "Application is running",
        "technology": "Python Flask"
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    })

# Get all products
@app.route('/products')
def get_products():
    return jsonify(products)

# Add product to cart
@app.route('/cart/add/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):

    for product in products:
        if product["id"] == product_id:

            if product_id in cart:
                cart[product_id] += 1
            else:
                cart[product_id] = 1

            return jsonify({
                "message": "Product added to cart",
                "cart": cart
            })

    return jsonify({
        "error": "Product not found"
    }), 404


# Get product by ID
@app.route('/products/<int:product_id>')
def get_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return jsonify(product)

    return jsonify({
        "error": "Product not found"
    }), 404

# View shopping cart
@app.route('/cart', methods=['GET'])
def view_cart():

    cart_items = []

    for product in products:
        if product["id"] in cart:

            cart_items.append({
                "id": product["id"],
                "name": product["name"],
                "price": product["price"],
                "quantity": cart[product["id"]],
                "total": product["price"] * cart[product["id"]]
            })

    return jsonify({
        "cart": cart_items
    })

# Remove product from cart
@app.route('/cart/remove/<int:product_id>', methods=['DELETE'])
def remove_from_cart(product_id):

    if product_id in cart:
        del cart[product_id]

        return jsonify({
            "message": "Product removed from cart",
            "cart": cart
        })

    return jsonify({
        "error": "Product not found in cart"
    }), 404


# Place Order API
@app.route('/order/place', methods=['POST'])
def place_order():

    # Step 1: Check if cart is empty
    if not cart:
        return jsonify({
            "error": "Cart is empty"
        }), 400

    # Step 2: Calculate total amount
    total_amount = 0

    for product in products:
        if product["id"] in cart:
            total_amount += product["price"] * cart[product["id"]]

    # Step 3: Generate Order ID
    order_id = 1001 + len(orders)

    # Step 4: Create order details
    order = {
        "order_id": order_id,
        "items": cart.copy(),
        "total_amount": total_amount,
        "status": "Confirmed"
    }

    # Step 5: Save order
    orders.append(order)

    # Step 6: Empty the cart
    cart.clear()

    # Step 7: Return confirmation
    return jsonify({
        "message": "Order placed successfully",
        "order": order
    }), 201


# Get Order History API
@app.route('/orders', methods=['GET'])
def get_orders():

    return jsonify({
        "total_orders": len(orders),
        "orders": orders
    })




if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
