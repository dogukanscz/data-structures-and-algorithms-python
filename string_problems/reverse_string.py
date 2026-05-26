from MyStack import Stack

def rev_string(s):
    st = Stack()
    for ch in s:
        st.push(ch)
    result = ""
    while not st.is_empty():
        result += st.pop()
    return result

print(rev_string("hello"))