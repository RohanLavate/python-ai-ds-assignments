def Divisibility(a):
     if a%3==0 and a%5==0:
          print(a,"number is divisible by 3 and 5")
     else :
          print(a,"number is not divisible by 3 and 5")     

def main():
     No=int(input("Enter a number : "))
     Divisibility(No)

if __name__== "__main__":
     main()               