import streamlit as st
import numpy as np

# Page config (UI styling)
st.set_page_config(page_title="Tic Tac Toe", page_icon="🎮", layout="centered")

st.title("🎮 Tic Tac Toe Game")
st.markdown("### Player X vs Player O")

# Initialize session state
if "board" not in st.session_state:
    st.session_state.board = np.zeros((3,3), dtype=int)
    st.session_state.current_player = 1
    st.session_state.winner = None

# Win check function
def check_win(board):
    for i in range(3):
        if abs(np.sum(board[i, :])) == 3:
            return board[i, 0]
        if abs(np.sum(board[:, i])) == 3:
            return board[0, i]

    if abs(np.trace(board)) == 3:
        return board[0, 0]
    if abs(np.trace(np.fliplr(board))) == 3:
        return board[0, 2]

    if not np.any(board == 0):
        return 0  # draw

    return None

# Handle click
def make_move(r, c):
    if st.session_state.board[r, c] == 0 and st.session_state.winner is None:
        st.session_state.board[r, c] = st.session_state.current_player
        st.session_state.current_player *= -1
        st.session_state.winner = check_win(st.session_state.board)

# Draw board UI
st.markdown("### Game Board")

for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        value = st.session_state.board[i, j]
        label = " "
        if value == 1:
            label = "❌"
        elif value == -1:
            label = "⭕"

        cols[j].button(
            label,
            key=f"{i}-{j}",
            on_click=make_move,
            args=(i, j),
            use_container_width=True
        )

# Show game status
if st.session_state.winner == 1:
    st.success("🎉 Player X Wins!")
elif st.session_state.winner == -1:
    st.success("🎉 Player O Wins!")
elif st.session_state.winner == 0:
    st.warning("😐 It's a Draw!")
else:
    player = "X" if st.session_state.current_player == 1 else "O"
    st.info(f"Turn: Player {player}")

# Reset button
if st.button("🔁 Restart Game"):
    st.session_state.board = np.zeros((3,3), dtype=int)
    st.session_state.current_player = 1
    st.session_state.winner = None
