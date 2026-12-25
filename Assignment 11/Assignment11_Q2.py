def countDigit(A):
     count=0

     while A>0:
          A= A//10
          count += 1

     return count     

def main():
     Ans= 0
     number= int(input("enter a number : "))

     Ans=countDigit(number)
     print("number of count in",number,"is:",Ans)

if __name__=="__main__":
     main()          