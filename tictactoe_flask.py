import os
from flask import Flask, render_template, session, redirect, url_for, flash, request
import random
from datetime import datetime

app = Flask(__name__)
# It's important to set a secret key for session management
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'super_secret_key_for_tictactoe')


@app.after_request
def apply_compact_ui_and_signature(response):
    """Apply compact font/window sizing and add developer signature to HTML pages."""
    if response.mimetype == "text/html" and not response.direct_passthrough:
        html = response.get_data(as_text=True)
        ui_override = """
<style id="compact-ui-override">
    html { font-size: 13px !important; }
    body { font-size: 0.85rem !important; padding: 10px !important; }
    .container, .game-container, .card, main {
        max-width: 420px !important;
        padding: 14px 18px !important;
    }
    h1 { font-size: 1.4rem !important; margin-bottom: 8px !important; }
    h2, h3 { font-size: 1.1rem !important; margin-bottom: 6px !important; }
    table td, .cell, .board-cell, .board a, .board button {
        font-size: 1.35rem !important;
        padding: 6px !important;
    }
    button, .btn, input, select {
        font-size: 0.82rem !important;
        padding: 6px 10px !important;
    }
    #app-developer-signature {
        position: fixed;
        top: 8px;
        right: 12px;
        z-index: 9999;
        font-size: 11px;
        font-weight: 600;
        color: #1e293b;
        background: rgba(255, 255, 255, 0.9);
        border: 1px solid rgba(148, 163, 184, 0.55);
        padding: 4px 10px;
        border-radius: 999px;
        box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
        pointer-events: none;
        font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
</style>
<div id="app-developer-signature">Application developed by Faiz Reza</div>
"""
        if "</body>" in html:
            html = html.replace("</body>", f"{ui_override}</body>", 1)
        elif "</BODY>" in html:
            html = html.replace("</BODY>", f"{ui_override}</BODY>", 1)
        else:
            html += ui_override
        response.set_data(html)
    return response

def check_winner(board, player):
    """Check rows, columns and diagonals for a win."""
    for i in range(3):
        if all([cell == player for cell in board[i]]):  # Check row
            return True
        if all([board[j][i] == player for j in range(3)]):  # Check column
            return True
    if all([board[i][i] == player for i in range(3)]):  # Check main diagonal
        return True
    if all([board[i][2 - i] == player for i in range(3)]):  # Check anti diagonal
        return True
    return False

def is_board_full(board):
    """Check if all cells are filled."""
    return all([cell != " " for row in board for cell in row])

def archive_game_session():
    """Save the current game session to the archives."""
    if 'player_names' in session and 'game_history' in session and session['game_history']:
        if 'archived_sessions' not in session:
            session['archived_sessions'] = []
        
        session['archived_sessions'].append({
            'player_names': session['player_names'],
            'scores': session['scores'],
            'game_history': session['game_history'],
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        session.modified = True

@app.route("/", methods=["GET", "POST"])
def index():
    """Main game route."""
    if request.method == "POST":
        if 'player_names' in session:
            archive_game_session()
        session['player_names'] = {
            'X': request.form.get('player_x') or 'Player X',
            'O': request.form.get('player_o') or 'Player O'
        }
        session['scores'] = {'X': 0, 'O': 0, 'Tie': 0, 'Total': 0}
        session['game_history'] = []
        return redirect(url_for('index'))

    if 'player_names' not in session:
        return render_template("setup.html")

    if 'board' not in session:
        session['board'] = [[" " for _ in range(3)] for _ in range(3)]
        session['current_player'] = random.choice(["X", "O"])
        session['winner'] = None

    return render_template("index.html",
                           board=session['board'],
                           current_player=session['current_player'],
                           winner=session['winner'],
                           player_names=session.get('player_names'),
                           scores=session.get('scores'))

@app.route("/move/<int:row>/<int:col>")
def move(row, col):
    """Handle a player's move."""
    if 'winner' in session and session['winner']:
        flash("The game is already over!", "info")
        return redirect(url_for('index'))

    if session['board'][row][col] != " ":
        flash("Cell already taken. Try again.", "error")
        return redirect(url_for('index'))

    # Make the move
    current_player = session['current_player']
    session['board'][row][col] = current_player
    # To be sure the session is saved, especially with mutable objects
    session.modified = True

    # Check for winner
    if check_winner(session['board'], current_player):
        session['winner'] = current_player
        session['scores'][current_player] += 1
        session['scores']['Total'] += 1
        winner_name = session['player_names'][current_player]
        session['game_history'].append({
            'winner': winner_name,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        flash(f"{winner_name} wins!", "success")
    # Check for a tie
    elif is_board_full(session['board']):
        session['winner'] = "Tie"
        session['scores']['Tie'] += 1
        session['scores']['Total'] += 1
        session['game_history'].append({
            'winner': 'Tie',
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        flash("It's a tie!", "info")
    # Switch player
    else:
        session['current_player'] = "O" if current_player == "X" else "X"

    return redirect(url_for('index'))

@app.route("/reset")
def reset():
    """Start a new round (keeps scores)."""
    session.pop('board', None)
    session.pop('current_player', None)
    session.pop('winner', None)
    return redirect(url_for('index'))

@app.route("/history")
def history():
    """Display game history."""
    # Get archived sessions
    all_sessions = session.get('archived_sessions', [])[:]
    
    # Add current session if active and has history
    if 'player_names' in session and 'game_history' in session:
        current_session = {
            'player_names': session['player_names'],
            'scores': session['scores'],
            'game_history': session['game_history'],
            'timestamp': "Current Session",
            'is_current': True
        }
        all_sessions.append(current_session)
    
    # Reverse to show newest first
    all_sessions.reverse()
    return render_template("history.html", sessions=all_sessions)

@app.route("/quit")
def quit():
    """Quit the game, archive history, and clear current game data."""
    archive_game_session()
    keys_to_remove = ['board', 'current_player', 'winner', 'player_names', 'scores', 'game_history']
    for key in keys_to_remove:
        session.pop(key, None)
    return redirect(url_for('index'))

if __name__ == "__main__":
    # The app should be run in debug mode only for development
    app.run(debug=True)
