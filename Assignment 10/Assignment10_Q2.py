def SumOfNatural(N):
     ans=0
     for i in range(1,N+1):
          ans += i
     print(ans)

def main():
     Number = int(input("Enter a number : "))

     SumOfNatural(Number)

if __name__== "__main__":
     main()          