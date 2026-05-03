from flask import Flask, request, jsonify
from models import Kudos

app = Flask(__name__)
kudos_db = []

@app.route("/kudos", methods=["POST"])
def create_kudos():
    data = request.json
    new_kudos = Kudos(data["sender"], data["receiver"], data["message"])
    kudos_db.append(new_kudos)
    return jsonify({"message": "Kudos created"}), 201

@app.route("/kudos", methods=["GET"])
def get_kudos():
    return jsonify([k.to_dict() for k in kudos_db if k.is_visible])

@app.route("/kudos/<int:kid>/hide", methods=["PUT"])
def hide_kudos(kid):
    for k in kudos_db:
        if k.id == kid:
            k.is_visible = False
            return jsonify({"message": "Kudos hidden"})
    return jsonify({"error": "Not found"}), 404

@app.route("/kudos/<int:kid>", methods=["DELETE"])
def delete_kudos(kid):
    global kudos_db
    kudos_db = [k for k in kudos_db if k.id != kid]
    return jsonify({"message": "Deleted"})

if __name__ == "__main__":
    app.run(debug=True)
