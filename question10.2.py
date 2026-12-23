def Natural(no):
    sum=0
    for i in range(1,no+1):
        sum=sum+i
    print("sum is:",sum)    



def main():
    no=int(input("Enter the number:"))
    Natural(no)



if __name__=="__main__":
    main()