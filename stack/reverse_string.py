def Reverse_string(s):
    stack=[]

    for char in s:
        stack.append(char)

    result=""

    while stack:
        top=stack[-1]
        result+=top
        stack.pop()
    return result

if __name__=="__main__":
    String="Biman"
    print(Reverse_string(String))