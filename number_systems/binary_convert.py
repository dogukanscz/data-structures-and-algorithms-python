from MyDataEx.MyStack import Stack

def divide_by_2(decimal_num):
    rem_stack = Stack()
    while decimal_num > 0:
        rem=decimal_num % 2 #2 yerine çevirmek istediğin sistemi yazabilirsin
        rem_stack.push(rem)
        decimal_num //= 2 #aynı şekilde
    bin_string = ""
    while not rem_stack.is_empty():
        bin_string += str(rem_stack.pop())
    return bin_string

print(divide_by_2(1))
print(divide_by_2(2))
print(divide_by_2(3))
print(divide_by_2(4))
print(divide_by_2(5))