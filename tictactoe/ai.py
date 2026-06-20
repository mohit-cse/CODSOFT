from typing import List, Optional, Dict


def winner(board: List[str], letter: str) -> bool:
    b = board
    for row in range(3):
        if b[row * 3] == b[row * 3 + 1] == b[row * 3 + 2] == letter:
            return True
    for col in range(3):
        if b[col] == b[col + 3] == b[col + 6] == letter:
            return True
    if b[0] == b[4] == b[8] == letter:
        return True
    if b[2] == b[4] == b[6] == letter:
        return True
    return False


def available_moves(board: List[str]) -> List[int]:
    return [i for i, v in enumerate(board) if v == " "]


def minimax(board: List[str], player: str, ai_player: str, hu_player: str) -> Dict:
    # terminal checks
    if winner(board, ai_player):
        return {"score": 1}
    elif winner(board, hu_player):
        return {"score": -1}
    elif not available_moves(board):
        return {"score": 0}

    if player == ai_player:
        best = {"score": -float("inf"), "position": None}
    else:
        best = {"score": float("inf"), "position": None}

    for move in available_moves(board):
        board[move] = player
        sim_score = minimax(board, hu_player if player == ai_player else ai_player, ai_player, hu_player)
        board[move] = " "
        sim_score["position"] = move

        if player == ai_player:
            if sim_score["score"] > best["score"]:
                best = sim_score
        else:
            if sim_score["score"] < best["score"]:
                best = sim_score
    return best


def find_best_move(board: List[str], ai_player: str = "O") -> Optional[int]:
    hu_player = "X" if ai_player == "O" else "O"
    result = minimax(board[:], ai_player, ai_player, hu_player)
    return result.get("position")
