s = [1,2,3,4,5,6]

m = map(lambda x: x**3, s)
s_str = list(map(str, m))

# print(s_str)


# генератор списка

# gen = (x*2 for x in s)
# for x in gen:
#     print(x)

# функция генератор

# def func_gen(n):
#     for x in range(n):
#         yield x**3


# for x in func_gen(3):
#     print(x)
 
# a=121
# print(bin(a))        


# def get_bit(b, position):
#     """Возвращает значение бита в позиции position"""
#     return (b >> position) & 1


# -------------------------------
# def get_bit(flags, mask):
#     if flags & mask == mask:
#         return True
#     else:
#         return False


# # проверяем по маске проверяем биты
# x = get_bit(0b11010011, 0b10000000)
# print(bool(x))

# -----------------------------
# # включаем бит по маске проверяем биты
# x = 100
# flags = 0b01100100
# mask =  0b00001000
# rez = flags | mask
# # включаем получаем 0b01101100

# print(bin(rez))

# -------------------------------
# s={'s':'moskva', 'g':'gornoe'}
# print(s['g'])

# -------------------------------

# l = ('aaa', 'bbb', 'ccc','ddd','iii')
# b=l[3:]
# print(l[:])
# print(b[:])

# -----------------------
# *x, y = (1, 2, 3, 4)
# print(x,y, end=' ')

# x = [1, 10]

# print([*range(*x)])

# ----------------------------
cmd = "top"

match cmd:
    case command:
        print(f"Команда: {command}")
        
