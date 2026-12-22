
def sum(no):
    total=0
    for i in range(1,no+1):
        total=total+i
    return total

def main():
    num=int(input("Enter number :"))
    if(num<0):
        print("Enter positive number")
    else:
        ans=sum(num)
        print("Sum of ", num," natural numbers :", ans)

if __name__=="__main__":
    main()