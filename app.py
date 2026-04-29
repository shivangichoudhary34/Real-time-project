from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/order', methods=['POST'])
def order():
    data = request.form
    
    prices = {
          "veg_spring_roll": 120,
        "chicken_65": 150,
        "paneer_tikka": 200,
        "veg_biryani": 220,
        "chicken_biryani": 280,
        "butter_naan": 40,
        "paneer_butter_masala": 240,
        "coke": 40,
        "lemon_juice": 30,
        "coffee": 50,
        "ice_cream": 60,
        "brownie": 90
    }

    total = 0
    order_items = {}

    for item in prices:
        qty = int(data.get(item, 0))
        if qty > 0:
            order_items[item] = qty
            total += qty * prices[item]

    print("Order:", order_items)
    print("Total:", total)

    return f"<h2>Order Placed Successfully!</h2><h3>Total Amount: ₹{total}</h3>"

if __name__ == '__main__':
    app.run(debug=True)