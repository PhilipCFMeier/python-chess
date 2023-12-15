from pathlib import Path
import copy
import random
import logging, sys
from debug_helper import *
from typing_extensions import Self
import argparse

class Config:
    '''class used to hold configuration settings'''
    debug = False
    maxBoardSize = 26
    minBoardSize = 3

def location2index(loc: str) -> tuple[int, int]:
    '''converts chess location to corresponding x and y coordinates'''
    
    if loc[0].isalpha() == False or loc[0].islower() == False or loc[1:].isdigit() == False:
        raise ValueError("Invalid location.")
    
    if ord(loc[0]) - 96 > Config.maxBoardSize or int(loc[1:]) > Config.maxBoardSize or int(loc[1:]) < 1:
        raise ValueError("Invalid location.")
    
    return (ord(loc[0]) - 96, int(loc[1:]))
    
def index2location(x: int, y: int) -> str:
    '''converts pair of coordinates to corresponding chess location'''

    if x < 1 or x > Config.maxBoardSize or y < 1 or y > Config.maxBoardSize:
        raise ValueError("Invalid location. Values out of bounds.")
    
    return chr(int(x) + 96) + str(y)

class Piece:
    pos_x : int	
    pos_y : int
    side : bool #True for White and False for Black
    def __init__(self, pos_X : int, pos_Y : int, side_ : bool):
        '''sets initial values'''
        self.pos_x = pos_X
        self.pos_y = pos_Y
        self.side = side_

    def __eq__(self, __value: object) -> bool:
        '''checks if two pieces are equal'''
        if __value == None or __value.__class__ != self.__class__:
            return False
        
        if self.pos_x == __value.pos_x and self.pos_y == __value.pos_y and self.side == __value.side and self.__class__ == __value.__class__:
            return True
        return False
    
    def __str__(self) -> str:
        '''returns string representation of piece'''
        return self.plain_representation() + ":" + self.unicode_representation()  + ":pos_x=" +  str(self.pos_x)  + ":pos_y=" +  str(self.pos_y) + ":side=" + str(self.side)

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

    def is_move_diagonal(self, pos_X, pos_Y) -> bool:
        '''
        determines if the move proposed by pos_X and pos_Y is diagonal
        
        reference: https://www.chessprogramming.org/Diagonals (date of visit: 2023-11-13)
        no code was copied from the referenced website, 
        however, the function was modelled after the code on the referenced website
        '''
        if (self.pos_x - self.pos_y) + 7 == (pos_X - pos_Y) + 7:
            return True
        return False

    def is_move_anti_diagonal(self, pos_X, pos_Y) -> bool:
        '''
        determines if the move proposed by pos_X and pos_Y is anti-diagonal

        reference: https://www.chessprogramming.org/Anti-Diagonals (Date of visit: 2023-11-13)
        no code was copied from the referenced website, 
        however, the function was modelled after the code on the referenced website
        '''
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
        if Config.debug:
            logging.debug("Piece.remove_piece_at_position:" + "x:" + str(pos_X) + ",y:" + str(pos_Y) + ",B:" + str(B))
        
        if is_piece_at(pos_X, pos_Y, B):
            pieceAtPosition = piece_at(pos_X, pos_Y, B)
            if pieceAtPosition.side != self.side:
                try:
                     B[1].remove(pieceAtPosition)
                except:
                    pass
        return B

    def move_to(self, pos_X : int, pos_Y : int, B: tuple[int, list]) -> tuple[int, list]:
        '''returns new board resulting from move of this piece to given coordinates'''
        if Config.debug:
            logging.debug("Piece.move_to:" + "x:" + str(pos_X) + ",y:" + str(pos_Y))

        if pos_X < 1 or pos_Y < 1 or pos_X > B[0] or pos_Y > B[0]:
            raise ValueError("Invalid location. Values out of bounds.")

        newBoard = copy.deepcopy(B)
        self.remove_piece_at_position(pos_X, pos_Y, newBoard)
        newBoard[1].remove(piece_at(self.pos_x, self.pos_y, newBoard))
        newPiece = copy.deepcopy(self)
        newPiece.pos_x = pos_X
        newPiece.pos_y = pos_Y
        
        newBoard[1].append(newPiece)
        
        return newBoard

    def all_allowed_moves(self, B: tuple[int, list]) -> set[tuple[int, int]]:
        '''
        return all allowed moves for this piece
        '''
        allowedMoves = set()
        for x in range(1, B[0]+1):
            for y in range(1, B[0]+1):
                if self.can_move_to(x, y, B):
                    allowedMoves.add((x, y))
        return allowedMoves
    
    def find_piece_to_take(self, B:tuple[int, list]) -> Self:
        '''
        returns the first piece that can be taken by self
        '''
        for piece in [x for x in B[1] if x.side != self.side]:
            if self.can_move_to(piece.pos_x, piece.pos_y, B):
                return piece
            
    def find_checking_position(self, B: tuple[int, list]) -> tuple[int, int]:
        '''
        calculates if piece can get into a checking position
        returns the first position that it can check from, selected from all legal positions
        '''
        legalMoves = self.all_allowed_moves(B)
        for move in legalMoves:
            newBoard = self.move_to(move[0], move[1], B)
            if is_check(True, newBoard) == True:
                return (move[0], move[1])
        return None

Board = tuple[int, list[Piece]]

''''
imported here to make Board, Piece and Queen available to other modules
python should probably get a better module system
'''
from vector import *

def is_piece_at(pos_X : int, pos_Y : int, B: Board) -> bool:
    '''checks if there is piece at coordinates pox_X, pos_Y of board B'''

    if Config.debug:
        logging.debug("is_piece_at:" + "x:" + str(pos_X) + ",y:" + str(pos_Y) + ",B:" + str(B))

    if pos_X < 1 or pos_Y < 1 or pos_X > B[0] or pos_Y > B[0]:
        return False

    for piece in B[1]:
        if piece.pos_x == pos_X and piece.pos_y == pos_Y:
            return True
    return False
	
def piece_at(pos_X : int, pos_Y : int, B: Board) -> Piece:
    '''
    returns the piece at coordinates pox_X, pos_Y of board B 
    assumes some piece at coordinates pox_X, pos_Y of board B is present
    '''
    if Config.debug:
        logging.debug("piece_at:" + "x:" + str(pos_X) + ",y:" + str(pos_Y) + ",B:" + str(B))

    if pos_X < 1 or pos_Y < 1 or pos_X > B[0] or pos_Y > B[0]:
        return None

    if B != None and pos_X > 0 and pos_Y > 0:
        for piece in B[1]:
            if piece.pos_x == pos_X and piece.pos_y == pos_Y:
                return piece
    return None

class Queen(Piece):
    def can_reach(self, pos_X : int, pos_Y : int, B: Board) -> bool:
        '''
        checks if this queen can move to coordinates pos_X, pos_Y
        on board B according to rule [Rule1] and [Rule3] (see section Intro)
        Hint: use is_piece_at
        '''

        #is the new position outside of the board? Is the piece trying to move to its current position?
        if pos_X > B[0] or pos_Y > B[0] or pos_X < 1 or pos_Y < 1 or (pos_X == self.pos_x and pos_Y == self.pos_y):
            return False
        
        #references: 
        # https://www.chessprogramming.org/Sliding_Pieces
        # https://www.chessprogramming.org/Vector_Attacks
        # no code was copied from the referenced websites
        currentPosition = Vector(self.pos_x, self.pos_y)
        proposedPosition = Vector(pos_X, pos_Y)
        unitVector = makeUnitVector(currentPosition, proposedPosition)
        
        #is the move, in principal, allowed (is it diagonal, anti-diagonal or straight?) ?
        if (unitVector.x != 1.0 and unitVector.x != -1.0 and unitVector.x != 0.0) or (unitVector.y != 1.0 and unitVector.y != -1.0 and unitVector.y != 0.0):
            return False

        unitVector = Vector(int(unitVector.x), int(unitVector.y))

        #is there a piece blocking the way?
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
        if piece_at(self.pos_x, self.pos_y, newBoard) != None:
            newBoard[1].remove(piece_at(self.pos_x, self.pos_y, newBoard))
        if piece_at(pos_X, pos_Y, newBoard) != None:
            newBoard[1].remove(piece_at(pos_X, pos_Y, newBoard))
       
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
    def can_reach(self, pos_X : int, pos_Y : int, B: Board) -> bool:
        '''checks if this king can move to coordinates pos_X, pos_Y on board B according to rule [Rule2] and [Rule3]'''
        if Config.debug:
            logging.debug("King.can_reach:"+ "x:" + str(pos_X) + ",y:" + str(pos_Y))

        #is the proposed position within the bounds of the board?
        if pos_X > B[0] or pos_Y > B[0] or pos_X < 1 or pos_Y < 1 or (pos_X == self.pos_x and pos_Y == self.pos_y):
            return False
        
        #is there a piece at the proposed position, and if so, is it not an enemy piece?
        if is_piece_at(pos_X, pos_Y, B):
            if piece_at(pos_X, pos_Y, B).side == self.side:
                return False
        
        #is the proposed position within the allowed range of 1 square?
        if vectorDistance(Vector(self.pos_x, self.pos_y), Vector(pos_X, pos_Y)) != 1:
            return False
        
        return True

    def can_move_to(self, pos_X : int, pos_Y : int, B: Board) -> bool:
        '''
        checks if this king can move to coordinates pos_X, pos_Y on board B 
        according to all chess rules
        '''
        if Config.debug:
            logging.debug("King.can_move_to:" + "x:" + str(pos_X) + ",y:" + str(pos_Y))

        if self.can_reach(pos_X, pos_Y, B) == False:
            return False

        #would king be in check after the move?
        newBoard = copy.deepcopy(B)
        if piece_at(self.pos_x, self.pos_y, newBoard) != None:
            newBoard[1].remove(piece_at(self.pos_x, self.pos_y, newBoard))
        if piece_at(pos_X, pos_Y, newBoard) != None:
            newBoard[1].remove(piece_at(pos_X, pos_Y, newBoard))
        newPiece = copy.deepcopy(self)
        newPiece.pos_x = pos_X
        newPiece.pos_y = pos_Y
        newBoard[1].append(newPiece)
        if is_check(self.side, newBoard):
            return False

        return True    

    def move_to(self, pos_X : int, pos_Y : int, B: Board) -> Board:
        '''
        returns new board resulting from move of this king to coordinates pos_X, pos_Y on board B 
        assumes this move is valid according to chess rules
        '''
        if Config.debug:
            logging.debug("King.move_to:" + "x:" + str(pos_X) + ",y:" + str(pos_Y))

        return super().move_to(pos_X, pos_Y, B)

def checked_by(side: bool, B: Board) -> Piece:
    '''
    returns the piece that checks the opponent's king on board B
    '''
    if Config.debug:
        logging.debug("checked_by:" + "side:" + str(side) + ",B:" + str(B))

    kingList = [x for x in B[1] if isinstance(x, King) and x.side == side]

    if len(kingList) == 0:
        return None
    
    king = kingList[0]
    for piece in filter(lambda x: x.side != side , B[1]):
        if piece.can_reach(king.pos_x, king.pos_y, B):
            return piece
    return None
    
def checked_king(B: Board) -> King:
    '''
    returns the king that is checked on board
    '''
    for king in filter(lambda x: isinstance(x, King), B[1]):
        if is_check(king.side, B):
            return king
    return None

def is_check(side: bool, B: Board) -> bool:
    '''
    checks if configuration of B is check for side
    Hint: use can_reach
    '''
    if Config.debug:
        logging.debug("is_check:" + "side:" + str(side) + ",B:" + str(B))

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
    if Config.debug:
            logging.debug("is_checkmate:" + "side:" + str(side) + ",B:" + str(B))
    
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
        return True
    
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

def escape_check(B:Board) -> tuple[Piece, int, int]:
    '''
    returns the piece that, if moved to the returned position, will break check
    '''
    blackPieces = list([x for x in B[1] if x.side == False])

    king = checked_king(B)
    allowedMoves = king.all_allowed_moves(B)

    #can king get to safety?
    for move in allowedMoves:
        if king.can_move_to(move[0], move[1], B):
            return [king, move[0], move[1]]
        
    #can opponent be blocked?
    opponent = checked_by(False, B)
    currentPosition = Vector(opponent.pos_x, opponent.pos_y)
    proposedPosition = Vector(king.pos_x, king.pos_y)
    unitVector = makeUnitVector(currentPosition, proposedPosition)
    while currentPosition != proposedPosition:
        currentPosition += unitVector
    
        for piece in blackPieces:
            if piece.can_move_to(currentPosition.x, currentPosition.y, B):
                return [piece, currentPosition.x, currentPosition.y]
            
    return None

def is_stalemate(side: bool, B: Board) -> bool:
    '''
    checks if configuration of B is stalemate for side

    Hints: 
    - use is_check
    - use can_move_to 
    '''
    if Config.debug:
        logging.debug("is_stalemate:" + "side:" + str(side) + ",B:" + str(B))

    #is there a check and can it be broken?
    if is_check(side, B):
        if escape_check(B) != None:
            return False

    #can the king move to any legal position?
    try:
        king = [x for x in B[1] if isinstance(x, King) and x.side == side][0]
        for x in range(1, B[0]+1):
            for y in range(1, B[0]+1):
                if king.can_move_to(x, y, B):
                    return False
    except:
        return False
    
    return True

def parse_into_plain_position(fileentry:str) -> tuple[str, int]:
    '''
    Parses file entry into column and row
    Requirements:
    - The first character must be a alphabetical and lowercase
    - The second character(s) must be a digit
    '''
    cleaned = fileentry.strip().replace(",", "").replace(" ", "").replace("\n", "")
    column = cleaned[0]
    row = cleaned[1:]

    if column.isalpha() == False or column.islower == False or row.isdigit() == False:
        raise IOError("Position could not be parsed.")

    return (column, int(row))

def parse_and_convert_position(size, fileentry:str) -> tuple[int, int]:
    '''
    Parses file entry into index position
    '''
    if ord(fileentry[0:1]) - 96 > size or int(fileentry[1:]) > size:
        raise IOError("Position could not be parsed.")
    
    if fileentry[0:1].isalpha() == False or fileentry[0:1].islower == False:
        raise IOError("Position could not be parsed.")

    cleaned = fileentry.strip().replace(",", "").replace(" ", "").replace("\n", "")
    position = location2index(cleaned)

    return position

def parse_player_move(position:str) -> list[tuple[int, int]]:
    '''
    Parses player input into index position
    '''
    cleaned = position.strip()
    
    split = 0
    for i in range(1, len(cleaned)):
        if cleaned[i].isalpha() == True:
            split = i
    
    if split == 0:
        raise IOError("Position could not be parsed.")

    try:
        startingPosition = location2index(cleaned[0:split])
        endingPosition = location2index(cleaned[split:])
    except:
        raise IOError("Position could not be parsed.")

    return (startingPosition, endingPosition)

def is_configuration_position_unique(B: Board) -> bool:
    '''
    validates if the provided positions are unique
    '''
    
    for rhp in B[1]:
        for lhp in B[1]:
            if rhp.pos_x == lhp.pos_x and rhp.pos_y == lhp.pos_y and id(rhp) != id(lhp):
                return False
    return True

def read_board(fileName: str) -> Board:
    '''
    reads board configuration from file in current directory in plain format
    raises IOError exception if file is not valid (see section Plain board configurations)
    '''
    path = Path(fileName)
    
    if path.exists() == False:
        raise IOError("The path does not exist.")
    
    file = open(path, 'r')
    
    lines = file.readlines()
    size = lines[0].strip()
    
    if len(lines) != 3:
        raise IOError("The file does not have exactly 3 lines.")
    
    if size.isdigit() == False:
        raise IOError("The first line is not a number.")
    boardSize = int(size)

    if int(lines[0].strip()) < 1 or int(lines[0].strip()) > 26:
        raise IOError("The first line is not a number between 1 and 26.")

    #check if there is more than one position for a King in the second line
    if lines[1].count("K") > 1 :
        raise IOError("There is more than one position for a King or Queen in the second line.") 
    
     #check if there is more than one position for a King in the third line
    if lines[2].count("K") > 1 :
        raise IOError("There is more than one position for a King or Queen in the third line.") 
    
    pieces = []
    lineCounter = 1
    for line in lines[1:]:
        lineItems = line.rstrip(",").split(",")
        for item in [x for x in lineItems if x.strip() != ""]:
            item = item.strip()
            #check if second line items start with Q or K
            if item[0] != "K" and item[0] != "Q":
                raise IOError(f"The items in line {lineCounter} do not start with either a (uppercase) K or Q.")
            else:
                try:
                    position = parse_and_convert_position(boardSize, item[1:])
                except Exception as e:
                    raise e
                
                if lineCounter == 1:
                    side = True
                else:
                    side = False

                if item[0] == "K":
                    pieces.append(King(position[0], position[1], side))
                elif item[0] == "Q":
                    pieces.append(Queen(position[0], position[1], side))

        lineCounter += 1

    B = (boardSize, pieces)
    
    file.close()

    if is_configuration_position_unique(B) == False:
        raise IOError("One or more of the positions in the configuration file are occupied more than once.")

    return B
   
def save_board(fileName: str, B: Board) -> None:
    '''saves board configuration into file in current directory in plain format'''
    path = Path(fileName)
    
    try:
        file = open(path, 'w', encoding='utf-8')
        file.write(str(B[0]) + "\n")
        file.write("".join([x.plain_representation() + index2location(x.pos_x, x.pos_y) + "," for x in B[1] if x.side == True]).rstrip(",") + "\n")
        file.write("".join([x.plain_representation() + index2location(x.pos_x, x.pos_y) + "," for x in B[1] if x.side == False]).rstrip(",") + "\n")
    except Exception as e:
        raise IOError from e

def find_black_move(B: Board) -> tuple[Piece, int, int]:
    '''
    returns (P, x, y) where a Black piece P can move on B to coordinates x,y according to chess rules 
    assumes there is at least one black piece that can move somewhere

    Hints: 
    - use methods of random library
    - use can_move_to
    '''
    if Config.debug:
        logging.debug("find_black_move:" + "B:" + str(B))

    #if we are in a check, try to get out
    if is_check(False, B):
        return escape_check(B)

    #is there a way to check the opponent?
    #...with a queen?
    for piece in list([x for x in B[1] if x.side == False and isinstance(x, Queen)]):
        move = piece.find_checking_position(B)
        if move != None:
            return [piece, move[0], move[1]]

    #...with a king?
    for piece in list([x for x in B[1] if x.side == False and isinstance(x, King)]):
        move = piece.find_checking_position(B)
        if move != None:
            return [piece, move[0], move[1]]

    # can we take a piece?
    blackPieces = list([x for x in B[1] if x.side == False])
    for piece in blackPieces:
        move = piece.find_piece_to_take(B)
        if move != None:
            return [piece, move.pos_x, move.pos_y]

    #finally, select a random move
    piece = random.choice(blackPieces)
    allowedMoves = piece.all_allowed_moves(B)
    move = random.choice(list(allowedMoves))
    
    return [piece, move[0], move[1]]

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
    return unicodeBoard

def main_loop_game_status(B: Board) -> bool:
    '''
    determines status of game after a move
    returns True if game is over, False otherwise
    '''
    if is_checkmate(True, B):
        print("\nGame over. Black wins.")
        return True
    elif is_checkmate(False, B): 
        print("\nGame over. White wins.")
        return True
    elif is_stalemate(True, B) or is_stalemate(False, B):
        print("\nGame over. Stalemate.")
        return True
        
    return False

def parse_command_line() -> str:
    '''
    parses command line arguments
    returns filename for plain config file
    '''
    parser = argparse.ArgumentParser()
    parser.add_argument("filename", help="file name for initial configuration")
    parser.add_argument("-v", "--verbose", help="print debug output via logger", action="store_true")
    args = parser.parse_args()

    fileName = args.filename
    Config.debug = args.verbose
    
    if Config.debug:
        logging.basicConfig(stream=sys.stderr, level=logging.DEBUG)
        logging.debug("debug output enabled")

    return fileName

def prompt_for_filename() -> str:
    '''
    prompts the user for a file name or takes filename from command line positional argument
    returns filename as string
    '''
    fileName:str = ""
    if len(sys.argv) > 1:
       fileName = parse_command_line()

    if fileName == None or fileName.strip() == "":
        fileName = str(input("File name for initial configuration: "))

    return fileName

def save_game_and_quit(B: Board) -> None:
    '''
    saves the current game and quits
    '''
    print("\nFile name to store the configuration:")
    while True:
        
        filename = str(input()).strip()
        try:
            save_board(filename, B)
            break
        except IOError:
            print("\nThis is not a valid file name. File name to store the configuration:")
        
    print("\nThe game configuration saved.")

def main() -> None:
    '''
    runs the play

    Hint: implementation of this could start as follows:
    filename = input("File name for initial configuration: ")
    ...
    '''

    #prompt for filename and read board
    B = None
    fileName:str = ""
    while fileName.strip() != "QUIT" and B == None:
        try:
            fileName = prompt_for_filename()
            if fileName.strip() == "QUIT":
                return True
            B = read_board(fileName)
        except IOError:
            fileName = str(input("This is not a valid file. File name for initial configuration: "))

    #play the game
    prompt = ""
    currentSide = True
    gameRunning = True
    
    #print configuration
    print("\nThe configuration is:\n")
    print(conf2unicode(B))

    #main game loop
    while gameRunning:
        prompt = str(input("\nNext move of White:")).strip()
    
        if prompt == "QUIT":
            save_game_and_quit(B)
            gameRunning = False
        else:
            #white players move
            try:
                move = parse_player_move(prompt)
                
                start = move[0]
                end = move[1]
                playerPiece = piece_at(start[0], start[1], B)
                
                if piece_at(start[0], start[1], B) and playerPiece.side == True:
                    if playerPiece.can_move_to(end[0], end[1], B):
                        B = playerPiece.move_to(end[0], end[1], B)

                        print("\nThe configuration after White's move is:\n")
                        print(conf2unicode(B))

                        if main_loop_game_status(B) == False:
                            currentSide = False
                        else:            
                            gameRunning = False
                            continue
                    else:
                        print("\nThis is not a valid move #1.")
                else:
                    print("\nThis is not a valid move #2.")
            except (ValueError, IOError) as e:
                print(e)
                print("\nThis is not a valid move #3.")
        
        #black players move
        if currentSide == False:
            move = find_black_move(B)
            print("\nNext move of Black:",index2location(move[0].pos_x, move[0].pos_y) + index2location(move[1], move[2]))
            B = move[0].move_to(move[1], move[2], B)

            print("\nThe configuration after Black's move is:\n")
            print(conf2unicode(B))

            if not main_loop_game_status(B):
                currentSide = True
            else:            
                gameRunning = False

if __name__ == '__main__': #keep this in
   main()
