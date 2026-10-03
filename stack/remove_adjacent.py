def remove_adjacent(s):
    stack=[]

    for char in s:
        if stack and stack[-1]==char:
            stack.pop()
        else:
            stack.append(char)
    return "".join(stack)

if __name__=="__main__":
    s="abbca"
    print(remove_adjacent(s))