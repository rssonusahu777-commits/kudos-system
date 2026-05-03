# Kudos System 🚀

## Overview
A simple internal employee recognition system built with Flask.

## Features
- Give kudos to colleagues
- View public kudos feed
- Admin moderation (hide/delete)

## Run Locally
```bash
pip install -r requirements.txt
python app.py
```

## API Usage
### Create Kudos
POST /kudos

### Get Kudos
GET /kudos

### Hide Kudos
PUT /kudos/<id>/hide

### Delete Kudos
DELETE /kudos/<id>

## Screenshots (Example)
- Dashboard showing kudos feed
- Admin moderation panel
