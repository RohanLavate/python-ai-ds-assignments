def even(N):
     
     for i in range(1,N+1):
          if i%2==0:
               print(i)

def main():
     Number = int(input("Enter a number : "))

     even(Number)

if __name__== "__main__":
     main()          