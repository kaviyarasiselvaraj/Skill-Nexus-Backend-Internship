# Notes App Backend

## Project Description
This project is a REST API built using Python and Flask. It allows users to create, view, update, and delete notes. MongoDB is used to store the notes.

## Technologies Used
- Python
- Flask
- MongoDB Atlas
- PyMongo
- Postman

## Features
- Create a new note
- View all notes
- View a single note
- Update an existing note
- Delete a note
- Store notes in MongoDB

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/notes` | Create a new note |
| GET | `/notes` | Get all notes |
| GET | `/notes/<note_id>` | Get a single note |
| PUT | `/notes/<note_id>` | Update a note |
| DELETE | `/notes/<note_id>` | Delete a note |

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your MongoDB connection string:

```env
MONGO_URI=your_mongodb_connection_string
```

5. Run the application:

```bash
python app.py
```

## Testing
All CRUD operations were tested successfully using Postman.

## Author
Kaviyarasi