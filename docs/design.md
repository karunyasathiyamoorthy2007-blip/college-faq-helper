# Design

## Flow

1. Student or staff enters a question.
2. The app checks the question.
3. The app searches the college FAQ.
4. If no answer is found, it shows an unknown message.
5. If an answer is found, AI answers using that FAQ section.
6. If AI is not working, the app shows the FAQ text.

## Files

| File | Purpose |
|---|---|
| app.py | Runs the Flask application |
| service.py | Handles questions |
| faq.py | Searches the FAQ |
| ai.py | Connects to AI |
| limiter.py | Limits AI requests |
| data/faq.md | Stores college FAQ |
| templates/index.html | Web page |
| static/style.css | Page design |
| tests/ | Tests the application |

## Routes

| Route | Purpose |
|---|---|
| / | Opens the home page |
| /api/ask | Handles questions |
| /health | Checks whether the app is working |

## Decisions

- Use Python and Flask.
- Use word matching to search the FAQ.
- Keep the API key secret.
- Do not use a database.
- Show FAQ text if AI fails.

## Build Route

Python and Flask application.

Approved by: Shanmugapriya M

Date: 30-12-2026