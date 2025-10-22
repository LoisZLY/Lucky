

https://github.com/user-attachments/assets/bd474d38-cb95-4222-aec2-46bec8fc5204

# Energy Guide — Eastern-mystic Poetic CLI

A small CLI script that generates a poetic "energy guide" in English, using a mood keyword, date, and optional weather/name to produce a short, Eastern-mysticism–styled encouragement.

Files
- `energy_guide.py` — main script (Python 3.8+)
- `requirements.txt` — any needed packages (empty by default)
 - `app.py` — Flask web UI for interactive use
 - `templates/` — HTML templates for the web UI
 - `static/` — CSS and other static assets (style.css included)

Usage examples

python energy_guide.py --mood calm

python energy_guide.py --mood anxious --date 2025-10-22 --weather rain --name Mei

Notes
- The script is deterministic for element/direction based on date, but uses small random choices for phrasing.
- No external API calls. You can extend it to fetch real weather or tie into a web UI.

Web UI

1. Create and activate a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies and run the web app:

```bash
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

Multilingual UI

- The web UI includes a simple Chinese (中文) toggle. Open the page and click the "中文" button to switch labels to Chinese. The server receives the Chinese mood keyword as the main `mood` field.
- Static assets (CSS and JS) are in the `static/` folder: `style.css` and `main.js`.
