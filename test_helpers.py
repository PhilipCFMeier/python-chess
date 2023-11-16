import os

save_board_test_filename = "examp_save_function_test_remove.txt"
delete_test_file = True

def cleanup():
    if delete_test_file:
        os.remove(save_board_test_filename)