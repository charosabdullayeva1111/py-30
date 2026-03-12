# #5.02.2025
# #mavzu:
# n = 8
# board =[]
# for i in range (n):
#     row=[]
#     for j in range(n):
#         if(i+j)% 2 == 0:
#             row.append(1)
#         else:
#          row.append(0)
#     board.append(row)
# for row in board:
#     print(row)
    
# def is_valid_pawn_move(start,end):
#     if start[0] == end[0] and abs(start[1]-end[1]) == 1:
#         return True
#     return False
# start_pos =(0,1)
# end_pos =(0,2)
# if is_valid_pawn_move(start_pos, end_pos):
#     print("yurish to'g'ri")
# else:
#     print("yurish noto'g'ri")    
        
            
            

# Shaxmat doskasini yaratish
n = 8  # Doskaning o'lchami (8x8)
board = [[' ' for _ in range(n)] for _ in range(n)]

# Piyodaning boshlang'ich pozitsiyasini belgilash (masalan, a2)
board[1][0] = 'P'  # Piyoda a2 (doskaning 2-qatordagi 1-ustuni)

# Doskani chop etish
for row in board:
    print(row)

# Piyodaning yurishini tekshirish (faqat oldinga bitta katak yurishi mumkin)
def is_valid_pawn_move(start_row, start_col, end_row, end_col):
    if start_col == end_col and abs(start_row - end_row) == 1:
        return True
    return False

# Piyodaning yangi pozitsiyasini tekshirish (a2 -> a3)
start_pos = (1, 0)  # a2
end_pos = (2, 0)    # a3

# Yurishni tekshirish
if is_valid_pawn_move(start_pos[0], start_pos[1], end_pos[0], end_pos[1]):
    print("Yurish to'g'ri!")
else:
    print("Yurish noto'g'ri!")

