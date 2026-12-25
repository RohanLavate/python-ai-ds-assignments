#program which accepts one number and prints its factors

def factors(N):
     sFactor=""
     for i in range(1,N+1):
          if N%i==0:
               sFactor +=str(i)+","

     return sFactor

def main():
     number=int(input("Enter a number : "))
     Ans=factors(number)

     print("factors of number ",number,"is",Ans)

if __name__=="__main__":
     main()
