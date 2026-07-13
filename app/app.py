from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# In-memory storage
notes = []
next_note_id = 1


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "service": "Notes API",
        "version": "1.0.0",
        "status": "Running"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "UP"
    }), 200


@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(notes), 200


@app.route("/notes/<int:note_id>", methods=["GET"])
def get_note(note_id):
    for note in notes:
        if note["id"] == note_id:
            return jsonify(note), 200

    return jsonify({
        "message": "Note not found"
    }), 404


@app.route("/notes", methods=["POST"])
def create_note():
    global next_note_id

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Request body is required"
        }), 400

    title = data.get("title")
    content = data.get("content")

    if not title or not content:
        return jsonify({
            "message": "Both title and content are required"
        }), 400

    note = {
        "id": next_note_id,
        "title": title,
        "content": content,
        "created_at": datetime.utcnow().isoformat() + "Z"
    }

    notes.append(note)
    next_note_id += 1

    return jsonify(note), 201


@app.route("/notes/<int:note_id>", methods=["PUT"])
def update_note(note_id):

    data = request.get_json()

    for note in notes:

        if note["id"] == note_id:

            note["title"] = data.get("title", note["title"])
            note["content"] = data.get("content", note["content"])

            return jsonify(note), 200

    return jsonify({
        "message": "Note not found"
    }), 404


@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):

    for note in notes:

        if note["id"] == note_id:
            notes.remove(note)

            return jsonify({
                "message": "Note deleted successfully"
            }), 200

    return jsonify({
        "message": "Note not found"
    }), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
