import unittest
from tictactoe_flask import app, check_winner, is_board_full


class TicTacToeTestCase(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_check_winner_row_col_diag(self):
        row_win = [["X", "X", "X"], [" ", "O", " "], ["O", " ", " "]]
        col_win = [["O", "X", " "], ["O", "X", " "], ["O", " ", "X"]]
        diag_win = [["X", "O", " "], [" ", "X", "O"], [" ", " ", "X"]]
        anti_diag_win = [[" ", "X", "O"], ["X", "O", " "], ["O", " ", " "]]

        self.assertTrue(check_winner(row_win, "X"))
        self.assertTrue(check_winner(col_win, "O"))
        self.assertTrue(check_winner(diag_win, "X"))
        self.assertTrue(check_winner(anti_diag_win, "O"))
        self.assertFalse(check_winner(row_win, "O"))

    def test_is_board_full(self):
        full_board = [["X", "O", "X"], ["O", "X", "O"], ["O", "X", "O"]]
        open_board = [["X", "O", "X"], ["O", " ", "O"], ["O", "X", "O"]]

        self.assertTrue(is_board_full(full_board))
        self.assertFalse(is_board_full(open_board))

    def test_routes_and_signature_injection(self):
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        html = resp.get_data(as_text=True)
        self.assertIn("Application developed by Faiz Reza", html)
        self.assertIn("compact-ui-override", html)

        # Start a game session
        resp_post = self.client.post(
            "/",
            data={"player_x": "Alice", "player_o": "Bob"},
            follow_redirects=True,
        )
        self.assertEqual(resp_post.status_code, 200)
        self.assertIn("Application developed by Faiz Reza", resp_post.get_data(as_text=True))

        # Make a move, check history, reset, quit
        move_resp = self.client.get("/move/0/0", follow_redirects=True)
        self.assertEqual(move_resp.status_code, 200)

        hist_resp = self.client.get("/history")
        self.assertEqual(hist_resp.status_code, 200)
        self.assertIn("Application developed by Faiz Reza", hist_resp.get_data(as_text=True))

        reset_resp = self.client.get("/reset", follow_redirects=True)
        self.assertEqual(reset_resp.status_code, 200)

        quit_resp = self.client.get("/quit", follow_redirects=True)
        self.assertEqual(quit_resp.status_code, 200)


if __name__ == "__main__":
    unittest.main()
