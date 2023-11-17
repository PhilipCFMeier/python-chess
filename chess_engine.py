from chess_puzzle import *

def find_checking_position(B: Board, piece: Piece) -> tuple[Piece, int, int]:
    '''
    calculates if piece can get into a checking position
    returns the first position that can check, selected from all legal positions
    '''
    legalMoves = piece.all_allowed_moves(B)
    for move in legalMoves:
        newBoard = piece.move_to(move[0], move[1], B)
        if is_check(True, newBoard) == True:
            return (piece, move[0], move[1])
    return None

def escape_check(B:Board) -> tuple[Piece, int, int]:
    '''
    returns the piece that, if moved to the returned position, will break check
    '''
    blackPieces = list([x for x in B[1] if x.side == False])

    king = checked_king(B)
    allowedMoves = king.all_allowed_moves(B)

    if len(allowedMoves) == 0:
        return None

    #can king get to safety?
    for move in allowedMoves:
        if king.can_move_to(move[0], move[1], B):
            return (king, move[0], move[1])
        
    #can opponent be blocked?
    opponent = checked_by(False, B)
    currentPosition = Vector(opponent.pos_x, opponent.pos_y)
    proposedPosition = Vector(king.pos_x, king.pos_y)
    unitVector = makeUnitVector(currentPosition, proposedPosition)
    while currentPosition != proposedPosition:
        currentPosition += unitVector
        for piece in blackPieces:
            if piece.can_move_to(currentPosition.x, currentPosition.y, B):
                return (piece, currentPosition.x, currentPosition.y)
            
    return None