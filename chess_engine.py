def find_checking_position(B: Board, piece: Piece) -> tuple[Piece, int, int]:
    '''
    calculates if piece can get into a checking position
    '''
    allowedMoves = piece.all_allowed_moves(B)
    for move in allowedMoves:
        newBoard = piece.move_to(move[0], move[1], B)
        if is_check(True, newBoard) == True:
            return (piece, move[0], move[1])
    return None