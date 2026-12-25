# accepts one number and prints that many number starting from number 1

def number(N):

     Result = ""
     for i in range(1,N+1):
          Result += str(i)

     return Result

def main():
     no = int(input("Enter a number : "))

     Ans = number(no)   
     print(Ans)

if __name__ == "__main__":
     main()       