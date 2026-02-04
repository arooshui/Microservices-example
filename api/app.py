from flask import Flask,jsonify,request
app = Flask(__name__)

students= [
    {"id":1, "name":"aru"},
    {"id":2,"name":"varv"}
]

@app.route("/students",methods =["GET"])
def get_students():
    name = request.args.get("name")
    if name:
        result = [s for s in students if s["name"]==name]
        return jsonify(result)
    return jsonify(students)

@app.route("/students/<int:id>" , methods = ["GET"])
def get_student(id):
    for s in students:
        if s["id"]==id:
            return jsonify(s)
    return jsonify({"error":"not found"}),404

@app.route("/students" , methods =["POST"])
def add_student():
    data = request.json
    students.append(data)
    return jsonify(data),201

@app.route("/students/<int:id>" , methods = ["PUT"])
def update_student(id):
    data = request.json
    for s in students:
        if s["id"]==id:
            s["name"] = data["name"]
            return jsonify(s)
    return jsonify({"error":"not found"}),404

@app.route("/students/<int:id>", methods = ["DELETE"])
def delete_student(id):
    for s in students:
        if s["id"]==id:
            students.remove(s)
            return jsonify(s)
    return jsonify({"error":"not found"}),404
if __name__ =="__main__":
    app.run(debug=True)


