def printPiece(piece):

    for x in piece:
        print(type(x))
        print(x.pos_x)
        print(x.pos_y)
        print(x.side)

def compareTupleList(list1, list2):
    for x in list1:
        found = False
        for y in list2:
            if x[0] == y[0] and x[0] == y[0]:
                found = True
        if found == False:
            return False
        
    return True