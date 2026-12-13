# Bhoomiwise

A responsive property discovery homepage and Python API demo, configured as a Cloudflare Worker with static assets.

## Local development

Run the existing standard-library Python demo server:

```powershell
python server.py
```

Open http://127.0.0.1:8000. Try PIN codes `560001`, `110001`, `400001`, `600001`, and `700001`.

## Cloudflare Workers

This project uses a Python Worker for `/api/properties` and serves `index.html` through Workers Static Assets. Python Worker dependencies are declared in `pyproject.toml`.

Python Workers currently require Python 3.13 or newer for local tooling.

```powershell
uv run pywrangler dev
uv run pywrangler deploy
```

The listings are fictional sample data for the foundation phase. Replace them with verified inventory before presenting results as real offers.

