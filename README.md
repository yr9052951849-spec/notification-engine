# Notification Engine – FastAPI
### Intelligent Notification Decision System with Duplicate & Fatigue Control

---

## Overview

This project implements a backend notification decision engine built using **FastAPI**.

The system evaluates incoming notification events and determines whether they should be delivered or suppressed based on rule-based filtering logic.

It includes:

- Expiry validation  
- Exact duplicate detection  
- Near duplicate similarity checks  
- Hourly fatigue control per user  
- Structured API responses  

---

## Objectives

The system is designed to:

- Prevent duplicate notifications  
- Suppress near-identical messages  
- Avoid notification fatigue  
- Block expired events  
- Provide clear reasoning for each decision  

Each request returns:

- `decision` → Now / Never  
- `reason` → Explanation of why  

---

## Decision Flow

When a request hits `/evaluate`, the system performs:

1. Expiry Check  
2. Exact Duplicate Check  
3. Near Duplicate Detection  
4. Hourly Fatigue Validation  
5. Final Decision Response  

Possible outcomes:

- `"Now"` → Notification is delivered  
- `"Never"` → Notification is suppressed  

---

## Project Structure

```md
notification_engine/
│
├── main.py              # FastAPI entry point
├── decision_engine.py   # Core decision logic
├── dedupe.py            # Duplicate detection
├── fatigue.py           # Hourly limit control
├── models.py            # Pydantic schema
├── storage.py           # In-memory storage
└── .gitignore
## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/notification-engine.git
cd notification-engine
```

### 2. Create virtual environment (optional but recommended)

```bash
python -m venv venv
```

Activate environment:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn
```

---

## How to Run

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Server runs at:

```text
http://127.0.0.1:8000
```

Interactive API documentation (Swagger UI):

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

---

### POST `/evaluate`

Evaluates a notification event and returns a decision.

#### Example Request

```json
{
  "user_id": "user_1",
  "event_type": "message",
  "message": "New message from Rahul",
  "source": "chat_service",
  "priority_hint": "medium",
  "timestamp": "2026-02-26T12:00:00Z",
  "channel": "push",
  "metadata": {},
  "dedupe_key": null,
  "expires_at": null
}
```

#### Example Response – Delivered

```json
{
  "decision": "Now",
  "reason": "Default"
}
```

#### Example Response – Exact Duplicate

```json
{
  "decision": "Never",
  "reason": "Exact Duplicate"
}
```

#### Example Response – Near Duplicate

```json
{
  "decision": "Never",
  "reason": "Near Duplicate"
}
```

---

### POST `/reset`

Clears in-memory notification history.

#### Example Response

```json
{
  "status": "Memory Cleared"
}
```

---

## Decision Reasons

The API may return the following reasons:

- `Default`
- `Expired`
- `Exact Duplicate`
- `Near Duplicate`
- `Hourly Limit Exceeded`

---

## Core Modules

### `decision_engine.py`
Coordinates all validation rules and produces the final decision.

### `dedupe.py`
Handles:
- Exact duplicate detection
- Near duplicate similarity comparison

### `fatigue.py`
Tracks notifications per user and enforces hourly limits.

### `storage.py`
Maintains in-memory state for:
- User message history
- Notification timestamps

### `models.py`
Defines request schema using Pydantic.

---

## Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic

---

## Future Improvements

- Persistent storage (Redis / PostgreSQL)
- Configurable rate limits
- Structured logging
- Docker support
- Authentication & API keys
- Unit testing suite
- CI/CD integration

