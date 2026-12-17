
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

db = client["todo_db"]
tasks_collection = db["tasks"]


@app.route("/")
def home():
    return jsonify({"message": "To-Do List REST API is running!"})


# Add a new task
@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()

    if not data or not data.get("title"):
        return jsonify({"error": "Task title is required"}), 400

    task = {
        "title": data["title"],
        "completed": False
    }

    result = tasks_collection.insert_one(task)

    return jsonify({
        "message": "Task added successfully",
        "task_id": str(result.inserted_id)
    }), 201


# Get all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = []

    for task in tasks_collection.find():
        task["_id"] = str(task["_id"])
        tasks.append(task)

    return jsonify(tasks), 200


# Update a task
@app.route("/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    if not ObjectId.is_valid(task_id):
        return jsonify({"error": "Invalid task ID"}), 400

    data = request.get_json()

    if not data:
        return jsonify({"error": "Request data is required"}), 400

    update_data = {}

    if "title" in data:
        update_data["title"] = data["title"]

    if "completed" in data:
        update_data["completed"] = data["completed"]

    if not update_data:
        return jsonify({"error": "No fields to update"}), 400

    result = tasks_collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task updated successfully"}), 200


# Delete a task
@app.route("/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    if not ObjectId.is_valid(task_id):
        return jsonify({"error": "Invalid task ID"}), 400

    result = tasks_collection.delete_one(
        {"_id": ObjectId(task_id)}
    )

    if result.deleted_count == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task deleted successfully"}), 200


if __name__ == "__main__":
    app.run(debug=True)
