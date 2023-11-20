from chess_puzzle import *



    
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