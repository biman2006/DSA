def Valid_paranthese(s):
    stack=[]

    for char in s:
        if char=='(' or char=='{' or char=='[':
            stack.append(char)
        else:
            if len(stack)==0:
                return False 
            elif stack[-1]=='(' and char==')':
                stack.pop()
            elif stack[-1]=='{' and char=='}':
                            stack.pop()
            elif stack[-1]=='[' and char==']':
                            stack.pop()
            else:
                   return False
    return len(stack)==0


if __name__=="__main__":
       s="}}}}"

       print(Valid_paranthese(s))