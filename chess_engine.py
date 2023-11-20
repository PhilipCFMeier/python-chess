from chess_puzzle import *



    
    
        for piece in blackPieces:
            if piece.can_move_to(currentPosition.x, currentPosition.y, B):
                return (piece, currentPosition.x, currentPosition.y)
            
    return None