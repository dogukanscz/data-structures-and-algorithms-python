from MyQueue import Queue

def rev_string(s):
    vowel = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    q = Queue()
    for ch in s:
        if ch not in vowel:
            q.enqueue(ch)
    result = ""
    while not q.is_empty():
        result += q.dequeue()
    return result

print(rev_string("hello"))
