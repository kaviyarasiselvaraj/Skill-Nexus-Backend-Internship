
from flask import Flask, request, jsonify
from pymongo import MongoClient
from dotenv import load_dotenv
from bson import ObjectId
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# MongoDB connection
client = MongoClient(os.getenv("MONGO_URI"))
db = client["notes_db"]
notes = db["notes"]


# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Notes App Backend is running!"
    })


# Create a new note
@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid JSON data"}), 400

    title = data.get("title")
    content = data.get("content")

    if not title or not content:
        return jsonify({
            "message": "Title and content are required"
        }), 400

    note = {
        "title": title,
        "content": content
    }

    result = notes.insert_one(note)

    return jsonify({
        "message": "Note created successfully",
        "note_id": str(result.inserted_id)
    }), 201


# Get all notes
@app.route("/notes", methods=["GET"])
def get_notes():
    all_notes = []

    for note in notes.find():
        all_notes.append({
            "id": str(note["_id"]),
            "title": note["title"],
            "content": note["content"]
        })

    return jsonify(all_notes), 200


# Get a single note
@app.route("/notes/<note_id>", methods=["GET"])
def get_note(note_id):
    if not ObjectId.is_valid(note_id):
        return jsonify({"message": "Invalid note ID"}), 400

    note = notes.find_one({"_id": ObjectId(note_id)})

    if not note:
        return jsonify({"message": "Note not found"}), 404

    return jsonify({
        "id": str(note["_id"]),
        "title": note["title"],
        "content": note["content"]
    }), 200


# Update a note
@app.route("/notes/<note_id>", methods=["PUT"])
def update_note(note_id):
    if not ObjectId.is_valid(note_id):
        return jsonify({"message": "Invalid note ID"}), 400

    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid JSON data"}), 400

    update_data = {}

    if "title" in data:
        update_data["title"] = data["title"]

    if "content" in data:
        update_data["content"] = data["content"]

    if not update_data:
        return jsonify({
            "message": "At least one field is required"
        }), 400

    result = notes.update_one(
        {"_id": ObjectId(note_id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        return jsonify({"message": "Note not found"}), 404

    return jsonify({
        "message": "Note updated successfully"
    }), 200


# Delete a note
@app.route("/notes/<note_id>", methods=["DELETE"])
def delete_note(note_id):
    if not ObjectId.is_valid(note_id):
        return jsonify({"message": "Invalid note ID"}), 400

    result = notes.delete_one({
        "_id": ObjectId(note_id)
    })

    if result.deleted_count == 0:
        return jsonify({"message": "Note not found"}), 404

    return jsonify({
        "message": "Note deleted successfully"
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
