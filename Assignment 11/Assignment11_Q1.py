def CheckPrime(N):
    if N <= 1:
        print("Not Prime Number")
    else:
        for i in range(2, N):
            if N % i == 0:
                print("Not Prime Number")
                break
        else:
            print("Prime Number")


def main():
    Number = int(input("Enter a number: "))
    CheckPrime(Number)

if __name__=="__main__":
    main()