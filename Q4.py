
def Even(num):
    result=[]
    for i in range(1,num+1):
        if(i%2==0):
            result.append(i)

    return result

def main():
    no=int(input("Enter number:"))
    if(no<0):
        print("Enter positive number")
    else:
        ans=Even(no)
        print(ans)


if __name__=="__main__":
    main()