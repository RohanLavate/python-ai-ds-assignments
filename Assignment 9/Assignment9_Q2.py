def ChkGreater(a,b):
     if a>b:
          print("1st number is greater:",a)
     elif b>a:
          print("2nd number is greater")

     else :
          print("both are equal")

def main():
     No1= int(input("Enter a first number : "))
     No2=int(input("Enter a 2nd number : "))

     ChkGreater(No1, No2)

if __name__ == "__main__":
     main()                    