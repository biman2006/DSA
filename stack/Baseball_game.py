def BaseBallGame(L):
    stack=[]
    result=0

    for char in L:
        if char!='C' and char!='D' and char!='+':
            stack.append(int(char))
        elif char=='D' and len(stack)!=0:
            stack.append(stack[-1]*2)
        elif char=='C' and len(stack)!=0:
            stack.pop()
        elif char=='+' and len(stack)>1:
            nums1=stack.pop()
            res=nums1+stack[-1]
            stack.append(nums1)
            stack.append(res)
    while(len(stack)!=0):
        result+=stack[-1]
        stack.pop() 

    return result


if __name__=="__main__":
    N=["5", "7", "9", "C", "+"]

    print(BaseBallGame(N))