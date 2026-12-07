# Quote Generator with History

A full-stack web application that fetches random quotes from an external API (`https://dummyjson.com/quotes/random`), prevents duplicates, persists history using SQLite, and displays the latest quote along with the last 10 historical entries.

## Tech Stack
* **Backend:** Python, Flask, SQLite, Requests
* **Frontend:** React, Vite, CSS

---

## Setup & Run Steps

### 1. Backend Setup
Open a terminal and navigate to the `backend` folder:
```bash
cd backend
python -m venv venv
# Activate virtual environment:
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
python app.py