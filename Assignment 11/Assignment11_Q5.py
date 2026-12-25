#Reverse of number--

def Reverse(A):
     sAns=""
     N=A
     
     while A>0:
          digit= A%10
          sAns += str(digit)
          A=A//10  

     if sAns==str(N):
          return True
     else:
          return False
def main():
     Ans= 0
     number= int(input("enter a number : "))

     Ans=Reverse(number)
     if Ans==True:
          print(number, "is palindrome")
     else:
          print(number, "is not palindrome")     

if __name__=="__main__":
     main()          