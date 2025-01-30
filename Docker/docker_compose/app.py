from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to Flask!</h1><p>This is a basic Python Flask app running in Docker.</p>"

@app.route("/about")
def about():
    return "<h1>About</h1><p>This is the About page of the Flask application.</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
