#Reverse of number--

def Reverse(A):
     sAns=""
     while A>0:
          digit= A%10
          sAns += str(digit)
          A=A//10  
     return sAns
def main():
     Ans= 0
     number= int(input("enter a number : "))

     Ans=Reverse(number)
     print("Reverse of ",number,"is:",Ans)

if __name__=="__main__":
     main()          