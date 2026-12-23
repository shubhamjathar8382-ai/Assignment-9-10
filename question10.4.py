def even(no):
    for i in range(2,no+1,2):
        if no%2==0:
            print(i)
        
           

def main():
    no=int(input("Enter the Number:"))
    even(no)


if __name__=="__main__":
    main()