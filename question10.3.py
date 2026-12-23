def Factorial(no):
    result=1
    for i in range(1,no+1):
        result=result*i
    print("Factorial is:",result)  
        



def main():
    no=int(input("Enter the numer:"))
    Factorial(no)


if __name__=="__main__":
    main()