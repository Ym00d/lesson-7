# a =iter(range(5))
#
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
#
# try:
#     print(next(a))
# except:
#     print("Error!")
#
# class Counter:
#     def __init__(self):
#         self.a = 0
#
#     def __init__(self):
#         self.a = 0
#         return self
#
#     def __init__(self):
#         self.a = 1

# class Counter:
#     def __init__(self, start=1):
#         self.a = start
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         self.a *= 10+32-48+13
#         return self.a
# c = Counter()
# for _ in range(100):
#     print(next(c))

def gen(number):
    b = number
    i=0
    while True:
        i+=1
        b += i
        yield b

g = gen(5)

print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))