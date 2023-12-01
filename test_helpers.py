import os

save_board_test_filename = "examp_save_function_test_remove.txt"
delete_test_file = True

def cleanup():
    if delete_test_file:
        try:
            os.remove(save_board_test_filename)
        except:
            pass

#Reference: this function uses code found in test_read_board1. Modifications were done by me. 
def compare_boards(B: tuple, B1: tuple) -> bool:
    for piece in B[1]:  #we check if every piece in B is also present in B1; if not, the test will fail
        found1 = False
        for piece1 in B1[1]:
            if piece == piece1:
                found1 = True

    for piece1 in B1[1]: #we check if every piece in B1 is also present in B; if not, the test will fail
        found2 = False
        for piece in B[1]:
            if piece == piece1:
                found2 = True
    
    return found1 and found2