def power8(x):
    c=0
    if x&(~(x&(x-1)))==x:
        while x>1:
            x>>=1
            c+=1
        if c%3==0:
            return True
        else:
            return False
    else:
        return False
n=int(input("Enter your number:"))
if power8(n):
    print(n,"is a power of 8")
else:
    print(n,"is not a power of 8")