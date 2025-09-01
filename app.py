from flask import Flask, jsonify

# create app
app = Flask(__name__)

# route (endpoint)
@app.route("/hello", methods=["GET"])
def hello():
    return jsonify({"message": "Hello, this is my first API!"}) 
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
