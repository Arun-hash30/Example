from flask import Flask
app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome, browse products"


@app.route("/login")
def login():
    return "Login page (draft)"


@app.route("/products")
def products():
    return ["Laptop", "Phone"]


@app.route("/cart")
def cart():
    return "Cart coming soon"


if __name__ == "__main__":
    app.run()