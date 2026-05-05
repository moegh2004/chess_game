# -*- coding: utf-8 -*-
import streamlit as st

# ==============================
# إعداد الصفحة
# ==============================
st.set_page_config(page_title="Chess", layout="centered")
st.title("لعبة الشطرنج ♟️")

# ==============================
# التحقق من صحة الحركة
# ==============================
def is_valid(r, row, col, roww, coll):
    try:
        # ♙ ♟
        if r == "♙" and (
            (roww == row-1 and coll == col and board[roww][coll] == " ")
            or ((coll == col-1 or coll == col+1) and (roww == row-1)
                and (board[roww][coll] in "♜♞♝♛♚♟"))
            or (row == 6 and roww == 4 and coll == col and
                board[roww][coll] == " " and board[row-1][col] == " ")
        ):
            return True

        if r == "♟" and (
            (roww == row+1 and coll == col and board[roww][coll] == " ")
            or ((coll == col-1 or coll == col+1) and (roww == row+1)
                and (board[roww][coll] in "♙♖♘♗♕♔"))
            or (row == 1 and roww == 3 and coll == col and
                board[roww][coll] == " " and board[row+1][col] == " ")
        ):
            return True

        # ♘ ♞
        if r in "♘♞" and (
            (abs(roww-row) == 2 and abs(coll-col) == 1) or
            (abs(roww-row) == 1 and abs(coll-col) == 2)
        ):
            return True

        # ♖ ♜
        if r in "♖♜" and (roww == row or coll == col):
            if col == coll:
                step = 1 if roww > row else -1
                for r_i in range(row + step, roww, step):
                    if board[r_i][col] != " ":
                        return False
                return True

            if row == roww:
                step = 1 if coll > col else -1
                for a in range(col + step, coll, step):
                    if board[row][a] != " ":
                        return False
                return True

        # ♗ ♝
        if r in "♗♝" and abs(roww-row) == abs(coll-col):
            step_row = -1 if row > roww else 1
            step_col = 1 if col < coll else -1
            a = row + step_row
            b = col + step_col
            while a != roww and b != coll:
                if board[a][b] != " ":
                    return False
                a += step_row
                b += step_col
            return True

        # ♕ ♛ (مبسطة)
        if r in "♕♛" and (
            (roww == row or coll == col) or
            abs(roww-row) == abs(coll-col)
        ):
            return True

        # ♔ ♚
        if r in "♔♚" and (
            abs(roww-row) <= 1 and abs(coll-col) <= 1
        ):
            return True

        return False

    except:
        return False


# ==============================
# كلاس اللعبة
# ==============================
class ChessGame:
    def __init__(self):
        self.player = 1
        self.selected = None
        self.create_board()

    def create_board(self):
        self.board = [
            ["♜","♞","♝","♛","♚","♝","♞","♜"],
            ["♟","♟","♟","♟","♟","♟","♟","♟"],
            [" "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "],
            ["♙","♙","♙","♙","♙","♙","♙","♙"],
            ["♖","♘","♗","♔","♕","♗","♘","♖"]
        ]

    def try_move(self, r, c):
        if self.selected is None:
            piece = self.board[r][c]
            if piece != " ":
                if (self.player == 1 and piece in "♙♖♘♗♕♔") or \
                   (self.player == 2 and piece in "♟♜♞♝♛♚"):
                    self.selected = (r, c)

        else:
            r1, c1 = self.selected
            piece_sel = self.board[r1][c1]

            # منع أكل قطعة من نفس اللاعب
            if (self.player == 1 and self.board[r][c] in "♙♖♘♗♕♔") or \
               (self.player == 2 and self.board[r][c] in "♟♜♞♝♛♚"):
                st.warning("You can't eat your piece ❌")
                self.selected = None

            elif is_valid(piece_sel, r1, c1, r, c):
                if (self.board[r][c] != "♚" and self.player == 1) or \
                   (self.board[r][c] != "♔" and self.player == 2):

                    self.board[r][c] = piece_sel
                    self.board[r1][c1] = " "
                    self.selected = None
                    self.player = 2 if self.player == 1 else 1

                else:
                    st.success(f"🏆 Player {self.player} has won!")
                    st.balloons()
                    if st.button("🔁 Play Again"):
                        st.session_state.game = ChessGame()
                        st.experimental_rerun()
            else:
                st.warning("Not valid move ❌")
                self.selected = None


# ==============================
# Session State
# ==============================
if "game" not in st.session_state:
    st.session_state.game = ChessGame()

game = st.session_state.game
board = game.board

# ==============================
# رسم اللوحة
# ==============================
for r in range(8):
    cols = st.columns(8)
    for c in range(8):
        if cols[c].button(board[r][c], key=f"{r}-{c}", use_container_width=True):
            game.try_move(r, c)

# ==============================
# معلومات اللعبة
# ==============================
st.markdown("---")
st.write("🎯 الدور الحالي:", f"Player {game.player}")

if game.selected is not None:
    st.warning(f"القطعة المختارة: {game.selected}")