from flask import Flask, request , jsonify
import requests
app = Flask(__name__)

@app.route("/calculate")
def calculate():
    a = int(request.args.get("a"))
    b = int(request.args.get("b"))

    add_res = requests.get(f"http://localhost:5001/add?a={a}&b={b}").json()
    sub_res = requests.get(f"http://localhost:5002/subtract?a={a}&b={b}").json()

    return jsonify({
        "addition": add_res["result"],
        "subtraction": sub_res["result"]
    })
if __name__ == "__main__":
    app.run(port=5003)