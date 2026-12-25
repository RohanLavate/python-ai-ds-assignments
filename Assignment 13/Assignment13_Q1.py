# area of rectangle

def recArea(A,B):
     Area= A*B
     print("Area of rectangle is : ", Area)

def main():
     length = int(input("Enter a length of rectangle :"))
     breadth= int(input("Enter a breadth of rectangle :"))
     recArea(length, breadth)

if __name__ == "__main__":
     main()          