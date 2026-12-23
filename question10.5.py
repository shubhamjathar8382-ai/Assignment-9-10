def OddNumber(no):
    for i in range(1,no+1):
        if i%2 != 0:
            print(i)


def main():
    no=int(input("Enter the Number:"))
    OddNumber(no)

if __name__=="__main__":
    main()