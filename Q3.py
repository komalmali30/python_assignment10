
def Factorial(num):
    fact=1
    
    for i in range(1,num+1):
        fact=fact*i
    return fact


def main():
    no=int(input("Enter number:"))
    if (no<0):
        print("Enter positive number")
    else:
        ans=Factorial(no)
        print("Factorial of ",no ," is :", ans)

if __name__=="__main__":
    main()