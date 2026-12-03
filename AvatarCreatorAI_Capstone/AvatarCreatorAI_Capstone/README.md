# AvatarCreator AI — Capstone Project

A polished, responsive avatar-creation studio built with **Python Flask, HTML, CSS and JavaScript**. The project is designed to run locally in VS Code and is suitable as a capstone/demo foundation.

## Features

- Responsive professional dashboard with dark/light theme
- Six style presets: Studio, Pixel Pop, Soft Pastel, Midnight Pro, Sunrise and Mint Mode
- Live avatar editor: skin tone, hair style, expression, accessory and background palette
- Randomize / “Surprise me” generator
- Export a custom avatar as **1024px PNG** or scalable SVG
- Save, edit, export and delete creations in a local gallery
- Local browser storage; no login or external AI API required
- Flask API endpoints for health, preset data and demo feedback validation
- Accessible labels, keyboard focus styles, responsive layout and reduced-motion support

## Important note about the “AI” label

This capstone currently uses a deterministic, client-side vector avatar generator. It does **not** call a hosted generative-AI model, train a model, upload photos, or require an API key. This makes the app runnable immediately and keeps avatar data local. To make it a true generative-AI system, connect a provider's image-generation API from the Flask backend and keep its API key in an environment variable; never put secret keys in browser JavaScript.

## Requirements

- Python 3.10 or newer recommended
- VS Code
- Internet connection only for optional Google Fonts; the app itself works without them

## Run in VS Code (Windows)

1. Extract `AvatarCreatorAI_Capstone.zip`.
2. Open VS Code.
3. Select **File → Open Folder** and choose `AvatarCreatorAI_Capstone`.
4. Open **Terminal → New Terminal**.
5. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

6. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this in the current terminal, then activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

7. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

8. Start the app:

   ```powershell
   python app.py
   ```

9. Open this URL in your browser: **http://127.0.0.1:5000**

Keep the terminal running while using the site. Press `Ctrl+C` in the terminal to stop the server.

## Project structure

```text
AvatarCreatorAI_Capstone/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── styles.css
    └── js/
        └── app.js
```

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Serves the web application |
| GET | `/api/health` | Returns app status and version |
| GET | `/api/presets` | Returns available style presets as JSON |
| POST | `/api/feedback` | Validates a demo feedback payload; does not store personal data |

Example test:
- Open `http://127.0.0.1:5000/api/health` in a browser.
- Open `http://127.0.0.1:5000/api/presets` to inspect the preset JSON.
- For feedback in Postman, send `POST http://127.0.0.1:5000/api/feedback`, choose **Body → raw → JSON**, and send:

```json
{
  "rating": 5,
  "message": "The editor is easy to use."
}
```

Expected status: `201 Created`.

## Data and privacy

Saved avatar configurations are stored in your browser's local storage, not in a database. Clearing browser data may remove them. Export your avatar if you need a separate backup.

## Suggested capstone improvements

1. Add a real image-generation provider behind a Flask service, using an environment variable for the API key.
2. Add user authentication and a database (SQLite/PostgreSQL) for saved projects.
3. Add avatar prompt presets, generation queue status and server-side rate limiting.
4. Add automated tests for Flask routes and client-side avatar settings.
5. Deploy to a platform that supports Python applications.

## Troubleshooting

- **`ModuleNotFoundError: No module named 'flask'`**: activate the virtual environment and run `python -m pip install -r requirements.txt`.
- **Page does not open**: make sure the terminal says Flask is running and visit `http://127.0.0.1:5000`.
- **Port 5000 is busy**: stop the other app using that port, or change the port in the final line of `app.py`.
- **PNG does not download**: try the SVG export; use a current version of Chrome or Edge.
