from flask import Flask, request, session, redirect, abort 
import logging
app = Flask(__name__)
app.secret_key = "luxora-secret"  

logging.basicConfig(filename="access.log", level=logging.INFO,
                    format="%(asctime)s %(message)s")

def log_access(resource, allowed):
    logging.info(f"user={session.get('username')} role={session.get('role')} "
                 f"resource={resource} allowed={allowed}")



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

        for u in users:
            if u["username"] == username and u["password"] == password:
                session["username"] = u["username"]
                session["role"] = u["role"]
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
    # FIX 1: must be logged in
    if "username" not in session:
        return redirect("/login")

    for o in orders:
        if o["id"] == order_id:
            # FIX 2: a customer may only see their own orders
            if session["role"] == "customer" and o["owner"] != session["username"]:
                log_access(f"/orders/{order_id}", False)
                abort(403)

            log_access(f"/orders/{order_id}", True)
            return f"""
                <h2>Order #{o["id"]}</h2>
                <p>Customer: {o["owner"]}</p>
                <p>Product: {o["product"]}</p>
                <p>Address: {o["address"]}</p>
                <p>Phone: {o["phone"]}</p>
                <a href='/'>Back</a>
            """
    return "Order not found", 404


@app.route("/admin")
def admin_panel():
    # must be logged in
    if "username" not in session:
        return redirect("/login")

    # FIX: only admins may open this page
    if session["role"] != "admin":
        log_access("/admin", False)
        abort(403)

    log_access("/admin", True)

    result = "<h2>Admin Panel - All Orders</h2>"
    for o in orders:
        result += f"<p>#{o['id']} - {o['owner']} - {o['product']} - {o['phone']}</p>"
    result += "<a href='/'>Back</a>"
    return result