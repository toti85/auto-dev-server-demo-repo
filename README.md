# Auto-Dev-Server Demo Repository

This repository contains demo applications for testing the auto-dev-server module:

- **nodejs-app/**: Node.js HTTP server demo
- **flask-app/**: Flask web application demo  
- **django-app/**: Django web application demo

The auto-dev-server module automatically detects these frameworks and starts development servers.

## Usage in Coder Templates

This repository is designed to be cloned into Coder workspaces where the auto-dev-server module will:

1. 🔍 **Detect** the framework types (Node.js, Flask, Django)
2. 📦 **Install** necessary dependencies
3. 🚀 **Start** development servers automatically

## Repository Structure

```
auto-dev-server-demo-repo/
├── README.md
├── nodejs-app/
│   ├── package.json
│   └── server.js
├── flask-app/
│   └── app.py
└── django-app/
    ├── manage.py
    └── demo_project/
        ├── __init__.py
        ├── settings.py
        └── urls.py
```

## Demo Content

Each framework demo returns a JSON response showing:
- Framework type
- Detection status
- Professional demo completion
- Timestamp
- Author information

Created for Coder auto-dev-server module demonstration.
