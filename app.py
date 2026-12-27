from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Paradise has a name</p>"