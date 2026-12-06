# Tic-Tac-Toe Web Application (Flask)

A lightweight, session-based Tic-Tac-Toe web application built with Python and Flask. Players can enter custom names, play multi-round matches, track scores, and review archived game history within their browser session.

---

## Features

- **Player Setup**: Configure custom names for Player `X` and Player `O`.
- **Interactive 3x3 Board**: Turn-based play with randomized starting player, win detection, and tie detection.
- **Scoreboard & Match History**: Tracks wins, ties, total rounds, and session archives with timestamps.
- **Compact UI**: Scaled layout and typography with a top-right developer attribution badge (`Application developed by Faiz Reza`).

---

## Project Structure

```text
tic-tac-toe/
├── .github/
│   └── workflows/
│       └── ci-cd.yml       # GitHub Actions CI/CD pipeline
├── templates/
│   ├── setup.html          # Player registration view
│   ├── index.html          # Main game board view
│   └── history.html        # Match history & archives view
├── tictactoe_flask.py      # Flask application & game logic
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignore rules
└── README.md               # Project documentation & disclaimer
```

---

## Prerequisites

- Python 3.9 or higher
- `pip` (Python package manager)

---

## Installation & Execution

1. **Clone the repository** (or download the source files):
   ```bash
   git clone <your-repository-url>
   cd tic-tac-toe
   ```

2. **Create and activate a virtual environment** (recommended):
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python tictactoe_flask.py
   ```
   Open your browser and navigate to:
   `http://127.0.0.1:5000`

> [!NOTE]
> By default, `tictactoe_flask.py` runs Flask's built-in development server with `debug=True`. For production or shared network use, disable debug mode, configure a strong `FLASK_SECRET_KEY` environment variable, and serve the app behind a production WSGI server (e.g., Gunicorn or Waitress).

---

## CI/CD Pipeline

This repository includes a GitHub Actions workflow at `.github/workflows/ci-cd.yml` that automatically runs on:
- Every `push` or `pull_request` modifying project files
- Manual triggers via **Actions → CI/CD Pipeline → Run workflow** (`workflow_dispatch`)

The pipeline installs dependencies from `requirements.txt`, validates Python syntax, runs automated Flask route/game-logic checks, and verifies packaging readiness.

---

## Disclaimer & Limitation of Liability

This software is provided **"AS IS"**, without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose, and non-infringement.

- **Use at Your Own Risk**: Users execute, modify, or deploy this program entirely at their own risk. It is intended solely for educational, demonstration, and personal entertainment purposes.
- **No Legal Liability**: In no event shall the developer (**Faiz Reza**) or any contributors be held liable for any direct, indirect, incidental, special, exemplary, or consequential damages (including, but not limited to, data loss, system disruption, security exposure, or loss of profits) arising in any way out of the use, misuse, or inability to use this software or environment.
- **Environment Responsibility**: Users are solely responsible for verifying compatibility, securing credentials/secret keys, and ensuring safe execution within their own local or hosted environments.
