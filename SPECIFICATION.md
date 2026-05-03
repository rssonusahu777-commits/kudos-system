# Kudos System Specification

## Overview
A system for employees to give kudos to colleagues with moderation support.

## Features
- Send kudos
- Public feed
- Admin moderation (hide/delete)

## Database Design
Kudos:
- id
- sender
- receiver
- message
- is_visible (default True)
- moderated_by
- moderated_at
- moderation_reason

## API Endpoints
POST /kudos
GET /kudos
PUT /kudos/<id>/hide
DELETE /kudos/<id>
