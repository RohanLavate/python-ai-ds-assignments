def SumOfDigits(A):
     sum=0
    
     

     while A>0:
          digit = A%10
          sum += digit
          A = A//10

     return sum    

def main():
     Ans= 0
     number= int(input("enter a number : "))

     Ans=SumOfDigits(number)
     print("sum of digits of ",number,"is:",Ans)

if __name__=="__main__":
     main()          