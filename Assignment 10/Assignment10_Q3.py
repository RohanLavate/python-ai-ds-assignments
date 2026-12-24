def factorial(N):
     ans=1
     for i in range(N,1,-1):
          ans *= i
     print(ans)

def main():
     Number = int(input("Enter a number : "))

     factorial(Number)

if __name__== "__main__":
     main()          