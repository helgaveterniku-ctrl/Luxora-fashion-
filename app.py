from flask import Flask, request, session, redirect

app = Flask(__name__)
app.secret_key = "luxora-sekret"  

@app.route("/")
def hello_world():
    return "<p>Paradise has a name</p>"

users = [
    {"username": "Roel", "password": "ad123min", "role": "admin"},
    {"username": "Samuel", "password":"sam345", "role": "employee"},
    {"username": "ana", "password": "ana09008", "role": "customer"},
    {"username": "ben", "password": "12we34", "role": "customer"},
]
orders = [
    {"id": 1, "owner": "ana", "product": "Winter Jacket", "address": "Brryli,Tirane", "phone": "+355696054231"},
    {"id": 2, "owner": "ana", "product": "Necklace", "address": "Brryli,Tirane", "phone": "+355696054231"},
    {"id": 3, "owner": "ben", "product": "Belt", "address": "Oxhaku,Tirane", "phone": "+355678097635"},
]
@app.route("/")
def home():
    return "<p>Welcome to LUXORA</p>"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # Look for a user whose username and password match the form
        for u in users:
            if u["username"] == ____ and u["password"] == ____:
                session["username"] = u["username"]
                session["role"] = ____
                return redirect("/")

        return "Invalid credentials. <a href='/login'>Try again</a>"

    return """
        <h2>LUXORA - Login</h2>
        <form method="post">
            <input name="username" placeholder="Username">
            <input name="password" type="password" placeholder="Password">
            <button type="submit">Log in</button>
        </form>
    """
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/orders/<int:order_id>")
def view_order(order_id):
    # VULNERABLE: no check of who owns the order
    for o in orders:
        if o["id"] == ____:                          # ⬅ NEW
            return f"""
                <h2>Order #{o["id"]}</h2>
                <p>Customer: {o[____]}</p>
                <p>Product: {o["product"]}</p>
                <p>Address: {o["address"]}</p>
                <p>Phone: {o["phone"]}</p>
                <a href='/'>Back</a>
            """                                      # ⬆ NEW: boshllëku te "Customer"
    return "Order not found", 404


@app.route("/admin")
def admin_panel():
    # VULNERABLE: only checks login, not role
    if "username" not in session:
        return redirect("/login")

    result = "<h2>Admin Panel - All Orders</h2>"
    for o in orders:
        result += f"<p>#{o['id']} - {o['owner']} - {o['product']} - {o['phone']}</p>"
    result += "<a href='/'>Back</a>"
    return result