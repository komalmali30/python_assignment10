def multiplicationTable(num):
    result=[]
    for i in range(1,11,1):
        result.append(num*i)
    return result



def main():
    no=int(input("Enter number :"))
    data =[]
    data=multiplicationTable(no)
    print(data)

if __name__=="__main__":
    main()