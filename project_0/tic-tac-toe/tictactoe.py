from typing import List, Tuple

"""
Tic Tac Toe Player
"""

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board: List[List[str]]):
    """
    Returns player who has the next turn on a board.
    """
    moves = 0
    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] != EMPTY:
                moves += 1

    return X if moves % 2 == 0 else O


def actions(board: List[List[str]]):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    actions_set = set()
    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == EMPTY:
                actions_set.add((row, col))

    return actions_set


def result(board: List[List[str]], action: Tuple[int, int]) -> List[List[str]]:
    """
    Returns the board that results from making move (i, j) on the board.
    """
    target_row, target_col = action
    is_valid = 0 <= action[0] < 3 and 0 <= action[1] < 3

    if board[target_row][target_col] != EMPTY or not is_valid:
        raise Exception(
            f"Invalid move! The target cell is not empty: Current value = {board[target_row][target_col]}"
        )

    curr_player = player(board=board)
    new_board: List[List] = list()
    for row in board:
        new_row = []
        for cell in row:
            new_row.append(cell)
        new_board.append(new_row)

    new_board[target_row][target_col] = curr_player
    return new_board


def winner(board: List[List[str]]) -> str | None:
    """
    Returns the winner of the game, if there is one.
    """
    has_winner, _winner = _has_winner_on_rows(board=board)
    if has_winner:
        return _winner

    has_winner, _winner = _has_winner_on_cols(board=board)
    if has_winner:
        return _winner

    has_winner, _winner = _has_winner_on_diagonals(board=board)
    if has_winner:
        return _winner

    return None


def _has_winner_on_rows(board: List[List[str]]) -> Tuple[bool, str | None]:
    for row in board:
        has_x_win = _all(data=row, target=X)
        if has_x_win:
            return True, X

        has_o_win = _all(data=row, target=O)
        if has_o_win:
            return True, O

    return False, None


def _has_winner_on_cols(board: List[List[str]]) -> Tuple[bool, str | None]:
    for col in range(len(board[0])):
        data = [board[0][col], board[1][col], board[2][col]]
        has_x_win = _all(data=data, target=X)
        if has_x_win:
            return True, X

        has_o_win = _all(data=data, target=O)
        if has_o_win:
            return True, O

    return False, None


def _has_winner_on_diagonals(board: List[List[str]]) -> Tuple[bool, str | None]:
    rows, cols = len(board), len(board[0])
    first_diagonal = [board[i][i] for i in range(rows)]
    has_x_win = _all(data=first_diagonal, target=X)
    if has_x_win:
        return True, X

    has_o_win = _all(data=first_diagonal, target=O)
    if has_o_win:
        return True, O

    second_diagonal = []
    col = 0
    for row in range(rows, 0, -1):
        second_diagonal.append(board[row - 1][col])
        col += 1

    has_x_win = _all(data=second_diagonal, target=X)
    if has_x_win:
        return True, X

    has_o_win = _all(data=second_diagonal, target=O)
    if has_o_win:
        return True, O

    return False, None


def _all(data: List[str], target: str):
    for item in data:
        if item != target:
            return False

    return True


def terminal(board: List[List[str]]):
    """
    Returns True if game is over, False otherwise.
    """
    has_winner = winner(board=board)
    if has_winner:
        return True

    empty_cells = 0
    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == EMPTY:
                empty_cells += 1

    if empty_cells == 0:
        return True

    return False


def utility(board: List[List[str]]):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """

    _winner = winner(board=board)
    if _winner == X:
        return 1

    if _winner == O:
        return -1

    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """

    if terminal(board=board):
        return None

    _player = player(board=board)

    if _player == X:
        _, max_result = _max_value(board=board)
        return max_result
    elif _player == O:
        _, min_result = _min_value(board=board)
        return min_result


def _max_value(board: List[List[str]]):
    if terminal(board=board):
        return utility(board=board), None

    v = -9999999999
    best_action = None
    available_actions = actions(board=board)
    for action in available_actions:
        result_board = result(board=board, action=action)
        new_v, _ = _min_value(result_board)
        if new_v > v:
            v = new_v
            best_action = action

    return v, best_action


def _min_value(board: List[List[str]]):
    if terminal(board):
        return utility(board=board), None

    v = 9999999
    best_action = None
    available_actions = actions(board=board)
    for action in available_actions:
        result_board = result(board=board, action=action)
        new_v, _ = _max_value(result_board)
        if new_v < v:
            v = new_v
            best_action = action

    return v, best_action
