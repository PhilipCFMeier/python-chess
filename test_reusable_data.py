from chess_puzzle import * 

'''
The following is taken from test_chess_puzzle.py. 
It was not written by me but by the respective author.
'''

wq1 = Queen(4,4,True)
wk1 = King(3,5,True)
wq2 = Queen(3,1,True)

bq1 = Queen(5,3,False)
bk1 = King(2,3,False)


B1 = (5, [wq1, wk1, wq2, bq1, bk1])

"""
  ♔  
   ♕ 
 ♚  ♛
     
  ♕  
"""

B2 = (5, [wk1, wq2, bq1, bk1])

"""
  ♔  
     
 ♚  ♛
     
  ♕  
"""


B3 = (5, [wk1, wq2, bq1, bk1])

"""
  ♔  
     
 ♚  ♛
     
  ♕  
"""