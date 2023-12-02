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

wq1a = Queen(1,1,True)
wq2a = Queen(2,1,True)

bq1a = Queen(4,3,False)
bk1a = King(1,5,False)

B4 = (5, [wq1a, wq2a, bq1a, bk1a])

"""
♔    
     
   ♛ 
     
♛♛   
"""

wq1b = Queen(1,1,True)
wq2b = Queen(5,5,True)

bq1b = Queen(4,3,False)
bk1b = King(1,5,False)

B5 = (5, [wq1b, wq2b, bq1b, bk1b])

"""
♔   ♛
     
   ♛ 
     
♛    
"""

wq1c = Queen(1,1,True)
wq2c = Queen(2,1,True)
bk1c = King(1,5,False)

B6 = (5, [wq1c, wq2c, bk1c])

"""
♔    
     
     
     
♛♛   
"""

wq1d = Queen(1,1,True)
wq2d = Queen(5,5,True)
bk1d = King(1,5,False)

B7 = (5, [wq1d, wq2d, bk1d])

"""
♔   ♛
     
     
     
♛    
"""

wq8a = Queen(4,4,True)
wk8b = King(3,5,True)
wq8c = Queen(3,1,True)

bq8d = Queen(5,3,False)
bk8e = King(2,3,False)


B8 = (5, [wq8a, wk8b, wq8c, bq8d, bk8e])

"""
  ♔  
   ♕ 
 ♚  ♛
     
  ♕  
"""

wq9a = Queen(4,4,True)
bk9b = King(4,5,False)
wq9c = Queen(4,3,True)
wk9d = King(1,1,True)

B9 = (5, [wq9a, bk9b, wq9c, wk9d])

wq10a = Queen(6,2,True)
bk10b = King(8,1,False)
wk10d = King(1,8,True)

B10 = (8, [wq10a, bk10b, wk10d])

wq11a = Queen(24,2,True)
bk11b = King(26,1,False)
wk11d = King(1,26,True)

B11 = (26, [wq11a, bk11b, wk11d])

wq12a = Queen(5,2,True)
bk12b = King(5,1,False)
wk12d = King(1,5,True)

B12 = (5, [wq12a, bk12b, wk12d])

wq13a = Queen(1,1,True)
bk13b = King(5,1,False)
wk13d = King(1,5,True)

B13 = (5, [wq13a, bk13b, wk13d])

#the following sequence of test data was largely auto generated in visual studo code
B14 = (26, [King(1,1,True), Queen(1,2,True), Queen(1,3,True), Queen(1,4,True), Queen(1,5,True), Queen(1,6,True), Queen(1,7,True), Queen(1,8,True), Queen(1,9,True), Queen(1,10,True), Queen(1,11,True), Queen(1,12,True), Queen(1,13,True), Queen(1,14,True), Queen(1,15,True), Queen(1,16,True), Queen(1,17,True), Queen(1,18,True), Queen(1,19,True), Queen(1,20,True), Queen(1,21,True), Queen(1,22,True), Queen(1,23,True), Queen(1,24,True), Queen(1,25,True), Queen(1,26,True), King(26,1,False), Queen(26,2,False), Queen(26,3,False), Queen(26,4,False), Queen(26,5,False), Queen(26,6,False), Queen(26,7,False), Queen(26,8,False), Queen(26,9,False), Queen(26,10,False), Queen(26,11,False), Queen(26,12,False), Queen(26,13,False), Queen(26,14,False), Queen(26,15,False), Queen(26,16,False), Queen(26,17,False), Queen(26,18,False), Queen(26,19,False), Queen(26,20,False), Queen(26,21,False), Queen(26,22,False), Queen(26,23,False), Queen(26,24,False), Queen(26,25,False), Queen(26,26,False)])