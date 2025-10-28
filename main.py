from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/hello")
def hello():
    return "hello"

@app.route("/hello/<name>")
def greetings(name):
    return f"Привет, {name}!"

if __name__ == "__main__":
    app.run(debug=True)