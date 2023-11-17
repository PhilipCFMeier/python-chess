from pathlib import Path
import copy
from debug_helper import *

def location2index(loc: str) -> tuple[int, int]:
    '''converts chess location to corresponding x and y coordinates'''
    if is_valid_position(0, loc) == False:
        raise ValueError("The provided location is not valid.")
    return (ord(loc[0]) - 96, int(loc[1]))
    
def index2location(x: int, y: int) -> str:
    '''converts pair of coordinates to corresponding chess location'''
    return chr(x + 96) + str(y)

class Piece:
    pos_x : int	
    pos_y : int
    side : bool #True for White and False for Black
    def __init__(self, pos_X : int, pos_Y : int, side_ : bool):
        '''sets initial values'''
        self.pos_x = pos_X
        self.pos_y = pos_Y
        self.side = side_
    
    def plain_representation(self) -> str:
        '''returns plain representation of piece'''
        if isinstance(self, Queen):
            return "Q"
        else:
            return "K"


    def unicode_representation(self) -> str:
        '''returns unicode representation of piece'''

        if isinstance(self, Queen):
            if self.side:
                return "\u2655"
            else:
                return "\u265B"
        else:
            if self.side:
                return "\u2654"
            else:
                return "\u265A"

    '''
    The function is_move_diagonal was modelled according to https://www.chessprogramming.org/Diagonals 
    (Date of visit: 2023-11-13)
    However, no code was copied from the referenced website
    '''
    def is_move_diagonal(self, pos_X, pos_Y) -> bool:
        '''determines if the move proposed by pos_X and pos_Y is diagonal'''
        if (self.pos_x - self.pos_y) + 7 == (pos_X - pos_Y) + 7:
            return True
        return False

    '''
    The function is_move_anti_diagonal was modelled according to https://www.chessprogramming.org/Anti-Diagonals 
    (Date of visit: 2023-11-13)
    However, no code was copied from the referenced website
    '''
    def is_move_anti_diagonal(self, pos_X, pos_Y) -> bool:
        '''determines if the move proposed by pos_X and pos_Y is anti-diagonal'''
        if (self.pos_x - self.pos_y) + (pos_X - pos_Y) == 0:
            return True
        return False
    
    def is_move_straight(self, pos_X, pos_Y) -> bool:
        '''determines if the move proposed by pos_X and pos_Y is on a straigt line'''
        if self.pos_y == pos_Y or self.pos_x == pos_X:
            return True
        return False

    def remove_piece_at_position(self, pos_X : int, pos_Y : int, B: tuple[int, list]) -> tuple[int, list]:
        '''removes piece at the given coordinates, if it belongs to the opponent'''
        if is_piece_at(pos_X, pos_Y, B):
            pieceAtPosition = piece_at(pos_X, pos_Y, B)
            if pieceAtPosition.side != self.side:
                B[1].remove(pieceAtPosition)
        return B

    def move_to(self, pos_X : int, pos_Y : int, B: tuple[int, list]) -> tuple[int, list]:
        '''returns new board resulting from move of this piece to given coordinates'''
        newBoard = copy.deepcopy(B)
        self.remove_piece_at_position(pos_X, pos_Y, newBoard)

        newBoard[1].remove(piece_at(self.pos_x, self.pos_y, newBoard))
        
        newPiece = copy.deepcopy(self)
        newPiece.pos_x = pos_X
        newPiece.pos_y = pos_Y
        
        newBoard[1].append(newPiece)

        return newBoard

    def all_allowed_moves(self, B: tuple[int, list]) -> list[tuple[int, int]]:
        '''
        return all allowed moves for this piece
        '''
        allowedMoves = []
        for x in range(1, B[0]+1):
            for y in range(1, B[0]+1):
                if self.can_move_to(x, y, B):
                    allowedMoves.append((x, y))
        return allowedMoves

Board = tuple[int, list[Piece]]

''''
imported here to make Board, Piece and Queen available to other modules
python should probably get a better module system
'''
from vector import *
from chess_engine import *

def is_piece_at(pos_X : int, pos_Y : int, B: Board) -> bool:
    '''checks if there is piece at coordinates pox_X, pos_Y of board B'''
    for piece in B[1]:
        if piece.pos_x == pos_X and piece.pos_y == pos_Y:
            return True
    return False
	
def piece_at(pos_X : int, pos_Y : int, B: Board) -> Piece:
    '''
    returns the piece at coordinates pox_X, pos_Y of board B 
    assumes some piece at coordinates pox_X, pos_Y of board B is present
    '''
    if B != None and pos_X > 0 and pos_Y > 0:
        for piece in B[1]:
            if piece.pos_x == pos_X and piece.pos_y == pos_Y:
                return piece
    return None

class Queen(Piece):
    def __init__(self, pos_X : int, pos_Y : int, side_ : bool):
        '''sets initial values by calling the constructor of Piece'''
        super().__init__(pos_X, pos_Y, side_)
	
    def can_reach(self, pos_X : int, pos_Y : int, B: Board) -> bool:
        '''
        checks if this queen can move to coordinates pos_X, pos_Y
        on board B according to rule [Rule1] and [Rule3] (see section Intro)
        Hint: use is_piece_at
        '''

        #is the new position outside of the board?
        if pos_X > B[0] or pos_Y > B[0] or pos_X < 1 or pos_Y < 1 or (pos_X == self.pos_x and pos_Y == self.pos_y):
            return False
        
        #is the move, in principle, allowed?
        if self.pos_x == pos_X or self.pos_y == pos_Y or self.is_move_diagonal(pos_X, pos_Y) or self.is_move_anti_diagonal(pos_X, pos_Y):
            pass
        else:
            return False
        
        #is there a piece blocking the way?
        print("pos_X: " + str(pos_X), " pos_Y: " + str(pos_Y), " self.pos_x: " + str(self.pos_x), " self.pos_y: " + str(self.pos_y))
        unitVector = makeUnitVector(Vector(self.pos_x, self.pos_y), Vector(pos_X, pos_Y))
        currentPosition = Vector(self.pos_x, self.pos_y)
        proposedPosition = Vector(pos_X, pos_Y)
        while currentPosition != proposedPosition:
            currentPosition += unitVector
            #check if a piece is in the way EXCEPT for the last position
            if is_piece_at(currentPosition.x, currentPosition.y, B) and currentPosition != proposedPosition:
                return False
        
        if is_piece_at(pos_X, pos_Y, B):
            if piece_at(pos_X, pos_Y, B).side == self.side:
                return False
        
        return True
    
    def can_move_to(self, pos_X : int, pos_Y : int, B: Board) -> bool:
        '''
        checks if this queen can move to coordinates pos_X, pos_Y
        on board B according to all chess rules
        
        Hints:
        - firstly, check [Rule1] and [Rule3] using can_reach
        - secondly, check if result of move is capture using is_piece_at
        - if yes, find the piece captured using piece_at
        - thirdly, construct new board resulting from move
        - finally, to check [Rule4], use is_check on new board
        '''
        #1.
        if self.can_reach(pos_X, pos_Y, B) == False:
            return False

        #2. and 3.
        newBoard = copy.deepcopy(B)
        newBoard[1].remove(piece_at(self.pos_x, self.pos_y, newBoard))

        #4.
        newPiece = copy.deepcopy(self)
        newPiece.pos_x = pos_X
        newPiece.pos_y = pos_Y
        newBoard[1].append(newPiece)
        if is_check(self.side, newBoard):
            return False
        
        return True

    def move_to(self, pos_X : int, pos_Y : int, B: Board) -> Board:
        '''
        returns new board resulting from move of this queen to coordinates pos_X, pos_Y on board B 
        assumes this move is valid according to chess rules
        '''
        return super().move_to(pos_X, pos_Y, B)

class King(Piece):
    def __init__(self, pos_X : int, pos_Y : int, side_ : bool):
        '''sets initial values by calling the constructor of Piece'''
        super().__init__(pos_X, pos_Y, side_)

    def can_reach(self, pos_X : int, pos_Y : int, B: Board) -> bool:
        '''checks if this king can move to coordinates pos_X, pos_Y on board B according to rule [Rule2] and [Rule3]'''

        #is the proposed position within the bounds of the board?
        if pos_X > B[0] or pos_Y > B[0] or pos_X < 1 or pos_Y < 1 or (pos_X == self.pos_x and pos_Y == self.pos_y):
            return False
        
        #is there a piece at the proposed position, and if so, is it an enemy piece?
        if is_piece_at(pos_X, pos_Y, B):
            if piece_at(pos_X, pos_Y, B).side == self.side:
                return False
        
        #is the proposed position within the allowed range of 1 square?
        if vectorDistance(Vector(self.pos_x, self.pos_y), Vector(pos_X, pos_Y)) != 1:
            return False
        
        return True

    def can_move_to(self, pos_X : int, pos_Y : int, B: Board) -> bool:
        '''checks if this king can move to coordinates pos_X, pos_Y on board B according to all chess rules'''
        if self.can_reach(pos_X, pos_Y, B) == False:
            return False

        #todo: check if the king is in check after the move

        return True    


    def move_to(self, pos_X : int, pos_Y : int, B: Board) -> Board:
        '''
        returns new board resulting from move of this king to coordinates pos_X, pos_Y on board B 
        assumes this move is valid according to chess rules
        '''
        return super().move_to(pos_X, pos_Y, B)

def checked_by(side: bool, B: Board) -> Piece:
    '''
    returns the piece that checks the opponent's king on board B
    side is the side that does not have the initiative
    '''
    #todo: what I say here about side makes no sense
    king = list(filter(lambda x: isinstance(x, King) and x.side == side , B[1]))[0]
    for piece in filter(lambda x: x.side != side , B[1]):
        if piece.can_reach(king.pos_x, king.pos_y, B):
            return piece
    return None
    
def checked_king(B: Board) -> King:
    '''
    returns the king that is checked on board
    '''
    for king in filter(lambda x: isinstance(x, King) , B[1]):
        if is_checkmate(king.side, B):
            return king
    return None

def is_check(side: bool, B: Board) -> bool:
    '''
    checks if configuration of B is check for side
    Hint: use can_reach
    '''
    if checked_by(side, B) != None:
        return True
    return False

def is_checkmate(side: bool, B: Board) -> bool:
    '''
    checks if configuration of B is checkmate for side

    Hints: 
    - use is_check
    - use can_move_to
    '''

    #1st check if there is a check
    if is_check(side, B) == False:
        return False
    
    #2nd check if there is a move that can be made to get out of check
    king = iter(filter(lambda x: isinstance(x, King) and x.side == side , B[1])).__next__()
    for x in range(1, B[0]+1):
        for y in range(1, B[0]+1):
            if king.can_move_to(x, y, B):
                return False

    #3rd check if there is a move that can be made to block the check
    queens = list(filter(lambda x: isinstance(x, Queen) and x.side == side , B[1]))
    if len(queens) == 0:
        return true

    checkingPiece = checked_by(side, B)
    checkedKing = checked_king(B)

    checkingPiecePosition = Vector(checkingPiece.pos_x, checkingPiece.pos_y)
    kingsPosition = Vector(checkedKing.pos_x, checkedKing.pos_y)
    unitVector = makeUnitVector(checkingPiecePosition, kingsPosition)

    while checkingPiecePosition != kingsPosition:
        checkingPiecePosition += unitVector
        for piece in [x for x in B[1] if x.side == side]: #filter(lambda x: x.side == side , B[1]):
            if piece.can_move_to(checkingPiecePosition.x, checkingPiecePosition.y, B):
                return False

    return True

def is_stalemate(side: bool, B: Board) -> bool:
    '''
    checks if configuration of B is stalemate for side

    Hints: 
    - use is_check
    - use can_move_to 
    '''

class PlainConfigurationError(Exception):
    ''''
    Raised when plain configuration file is not valid
    '''

    def __init__(self, msg):
        self.msg = msg

def parse_into_plain_position(fileentry:str) -> tuple[str, int]:
    '''
    Parses file entry into column and row
    Requirements:
    - The first character must be a alphabetical and lowercase
    - The second character(s) must be a digit
    '''
    cleaned = fileentry.strip().replace(",", "").replace(" ", "")
    column = cleaned[0]
    row = cleaned[1:]

    if column.isalpha() == False or column.islower == False or row.isdigit() == False:
        raise PlainConfigurationError("Position could not be parsed.")

    return (column, int(row))

def parse_into_indexed_position(fileentry:str) -> tuple[str, int]:
    '''
    Parses file entry into index position
    '''
    cleaned = fileentry.strip().replace(",", "").replace(" ", "")
    position = location2index(cleaned)

    return position

def parse_player_position(position:str) -> list(tuple[int, int]):
    '''
    Parses player input into index position
    '''
    cleaned = position.strip().split()
    startingPosition = location2index(cleaned[0:1])
    endingPosition = location2index(cleaned[1:2])

    return (startingPosition, endingPosition)

def is_valid_position(size:int, position:tuple[str, int]) -> bool:
    '''
    validates if the provided position is valid
    '''
    if size > 0:
        if ord(position[0]) - 96 > size or int(position[1]) > size:
            return False
    else:
        if position[0].isalpha() == False or position[0].islower == False or position[1].isdigit() == False:
            return False
    
    return True

def is_configuration_position_unique(positions: list[tuple[str, int]]) -> bool:
    '''
    validates if the provided positions are unique
    '''

    for i in range(len(positions)):
        for j in range(len(positions)):
            if i != j:
                if positions[i][0] == positions[j][0] and positions[i][1] == positions[j][1]:
                    return False
    
    return True

def validate_file(fileName: str) -> bool:
    '''
    validates plain configuration file and returns either True or False
    '''

    path = Path(fileName)
    
    if path.exists() == False:
        raise PlainConfigurationError("The path does not exist.")
    
    file = open(path, 'r')
    
    lines = file.readlines()
    if len(lines) != 3:
        raise PlainConfigurationError("The file does not have exactly 3 lines.")
    
    if lines[0].strip().isdigit() == False:
        raise PlainConfigurationError("The first line is not a number.")
    
    if int(lines[0].strip()) < 1 or int(lines[0].strip()) > 26:
        raise PlainConfigurationError("The first line is not a number between 1 and 26.")

    #todo: test_read_board1 fails because the configuration file gets rejected as it has 5 positions, but only 4 should be allowed

    '''
    #check if there is more than one position for a King or Queen in the second line
    if lines[1].count("K") > 1 or lines[1].count("Q") > 1:
        raise PlainConfigurationError("There is more than one position for a King or Queen in the second line.") 
    
     #check if there is more than one position for a King or Queen in the third line
    if lines[2].count("K") > 1 or lines[1].count("Q") > 1:
        raise PlainConfigurationError("There is more than one position for a King or Queen in the third line.") 
    '''
    
    secondLine = lines[1].split()
    thirdLine = lines[2].split()
    
    positions = []
    for i in range(len(secondLine)):
        item = secondLine[i].strip()

        #check if second line items start with Q or K
        if item[0] != "K" and item[0] != "Q":
            raise PlainConfigurationError("The items in the second line do not start with either a K or Q.")
        else:
            position = parse_into_plain_position(item[1:])
            #check if second line items contain a valid position for each item
            if is_valid_position(int(lines[0].strip()), position) == False:
                raise PlainConfigurationError("One of the items in the second line does not have a valid position.")
            
            positions.append(position)

    
    for i in range(len(thirdLine)):
        item = thirdLine[i].strip()

        #check if third line items start with Q or K
        if item[0] != "K" and item[0] != "Q":
            raise PlainConfigurationError("The items in the third line do not start with either a K or Q.")
        else:
            position = parse_into_plain_position(item[1:])
            #check if third line items contain a valid position for each item
            if is_valid_position(int(lines[0].strip()), position) == False:
                raise PlainConfigurationError("One of the items in the third line does not have a valid position.")
            
            positions.append(position)

    if is_configuration_position_unique(positions) == False:
        raise PlainConfigurationError("One or more of the positions in the configuration file are occupied more than once.")

    file.close()

    return True


def read_board(fileName: str) -> Board:
    '''
    reads board configuration from file in current directory in plain format
    raises IOError exception if file is not valid (see section Plain board configurations)
    '''
     
    try:
        validate_file(fileName)
    except:
        raise IOError

    path = Path(fileName)
    file = open(path, 'r')

    lines = file.readlines()

    size = int(lines[0].strip())
    
    secondLine = lines[1].split()
    thirdLine = lines[2].split()

    pieces = []

    for i in range(len(secondLine)):
        item = secondLine[i].strip()
        position = parse_into_indexed_position(item[1:])
        if item[0] == "K":
            pieces.append(King(position[0], position[1], True))
        elif item[0] == "Q":
            pieces.append(Queen(position[0], position[1], True))
    
    for i in range(len(thirdLine)):
        item = thirdLine[i].strip()
        position = parse_into_indexed_position(item[1:])
        if item[0] == "K":
            pieces.append(King(position[0], position[1], False))
        elif item[0] == "Q":
            pieces.append(Queen(position[0], position[1], False))

    file.close()

    return (size, pieces)
   
def save_board(fileName: str, B: Board) -> None:
    '''saves board configuration into file in current directory in plain format'''
    path = Path(fileName)
    
    try:
        file = open(path, 'w')
        file.write(str(B[0]) + "\n")
        
        for piece in list([x for x in B[1] if x.side == True]):
            file.write(piece.plain_representation() + index2location(piece.pos_x, piece.pos_y) + ",")
        file.write("\n")

        for piece in list([x for x in B[1] if x.side == False]):
            file.write(piece.plain_representation() + index2location(piece.pos_x, piece.pos_y) + ",")
        file.write("\n")

        file.close()

    except:
        raise IOError

def find_black_move(B: Board) -> tuple[Piece, int, int]:
    '''
    returns (P, x, y) where a Black piece P can move on B to coordinates x,y according to chess rules 
    assumes there is at least one black piece that can move somewhere

    Hints: 
    - use methods of random library
    - use can_move_to
    '''
    #if we are in a check, try to get out
    if is_check(False, B):
        return escape_check(B)

    #is there a way to check the opponent?
    #...with a queen?
    for piece in list([x for x in B[1] if x.side == False and isinstance(x, Queen)]):
        move = find_checking_position(B, piece)
        if move != None:
            return move

    #...with a king?
    for piece in list([x for x in B[1] if x.side == False and isinstance(x, King)]):
        move = find_checking_position(B, piece)
        if move != None:
            return move

    #finally, select a random move
    blackPieces = list([x for x in B[1] if x.side == False])
    piece = random.choice(blackPieces)
    allowedMoves = piece.all_allowed_moves(B)
    move = random.choice(allowedMoves)
    return (piece, move[0], move[1])


def conf2unicode(B: Board) -> str: 
    '''converts board cofiguration B to unicode format string (see section Unicode board configurations)'''
    
    unicodeBoard = ""
    size = B[0]
    for row in range(size, 0, -1):
        for column in range(1,size+1,1):
            if is_piece_at(column, row, B):
                piece = piece_at(column, row, B)
                unicodeBoard += piece.unicode_representation()
            else:
                unicodeBoard += "\u2001"
        unicodeBoard += "\n"
    print(unicodeBoard)
    return unicodeBoard

def main_loop_game_status(oldBoard: Board, side: bool) -> bool:
    if B != oldBoard:
        oldBoard = copy.deepcopy(B)
        if is_checkmate(side, B):
            if side == True:
                print("```Game over. White wins.```")
            else:
                print("```Game over. Black wins.```")
            return true
        elif is_stalemate(side, B):
            print("```Game over. Stalemate.```")
            return true
    return false

def main() -> None:
    '''
    runs the play

    Hint: implementation of this could start as follows:
    filename = input("File name for initial configuration: ")
    ...
    '''
    fileName = str(input("File name for initial configuration: "))

    B = None
    while fileName.strip() != "QUIT" and B == None:
        try:
            B = read_board(fileName)
        except IOError:
            fileName = str(input("This is not a valid file. File name for initial configuration: "))
    
    prompt = ""

    currentSide = True
    oldBoard = copy.deepcopy(B)

    gameRunning = True

    while gameRunning:
        print(conf2unicode(B))
        print("```Next move of White:```")
        prompt = str(input()).strip()

        if prompt == "QUIT":
            print("```File name to store the configuration:```")
            filename = str(input()).strip()
            try:
                save_board(filename, B)
            except IOError:
                #todo: handle errors
                print("```This is not a valid file name.```")
            
            print("```The game configuration saved.```")
            gameRunning = False
        else:
            move = parse_player_position(prompt)
            start = move[0]
            end = move[1]
            if piece_at(start[0], start[1], B):
                playerPiece = piece_at(start[0], start[1], B)
                if playerPiece.can_move_to(end[0], end[1], B):
                    B = playerPiece.move_to(end[0], end[1], B)
                    if not main_loop_game_status(oldBoard, currentSide):
                        currentSide = False
                    else:            
                        gameRunning = False
                continue
            else:
                print("```This is not a valid move.```")
                currentSide = True
                continue
        
        if currentSide == False:
            print("```Next move of Black:```")
            move = find_black_move(B)
            B = move[0].move_to(move[1], move[2], B)
            print(conf2unicode(B))
            if not main_loop_game_status(oldBoard, currentSide):
                currentSide = True
            else:            
                gameRunning = False
            

if __name__ == '__main__': #keep this in
   main()
