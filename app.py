from flask import Flask
app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome, login here"


@app.route("/login")
def login():
    return "Login page (draft)"


@app.route("/products")
def products():
    return "Products coming soon"


@app.route("/cart")
def cart():
    return "Cart coming soon"


if __name__ == "__main__":
    app.run()