# Basic Flask app

Files added:

- `app.py` - minimal Flask application
- `requirements.txt` - project dependencies

Run locally:

1. Create a virtual environment (recommended name: `.venv`):

```
python -m venv .venv
```

2. Install dependencies into the virtual environment:

```
.venv\\Scripts\\python -m pip install -r requirements.txt
```

3. Start the app:

```
.venv\\Scripts\\python app.py
```

## Cool Terms

- **Hot reload**: Rapidly reload code changes without restarting the server.
- **Containerization**: Packaging apps and dependencies into containers (Docker).
- **Microservice**: Small, single-purpose service that composes larger systems.
- **Serverless**: Run functions without managing server instances.
- **IaC (Infrastructure as Code)**: Declare infrastructure in code (e.g., Terraform).
- **Blue-Green Deployment**: Safer releases by switching between identical environments.
- **Canary Release**: Gradual rollout to a subset of users for safety.
- **Observability**: Collecting metrics, logs, and traces to understand systems.
