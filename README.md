# Kudos System 🚀

## Overview
The Kudos System is an internal employee recognition tool that allows team members to appreciate each other publicly.

## Features
- Send kudos to colleagues
- Public feed of recent kudos
- Admin moderation (hide/delete inappropriate content)
- Simple REST API

## Tech Stack
- Python (Flask)
- REST API
- In-memory data storage

## API Endpoints

### Create Kudos
POST /kudos

### Get Kudos Feed
GET /kudos

### Hide Kudos (Admin)
PUT /kudos/<id>/hide

### Delete Kudos (Admin)
DELETE /kudos/<id>

## How to Run

```bash
pip install -r requirements.txt
python app.py
---

# 📄 **UPDATED SPECIFICATION.md (Better version)**

👉 (Replace your old one with the full one I gave earlier — that is already correct)

---

# 📸 **Add Screenshot Section (VERY IMPORTANT)**

👉 Add this at bottom of README:

```markdown
## Screenshots

### API Response (Postman)
![API Screenshot](https://via.placeholder.com/800x400)
