# check weather it is vowel or not

def vowel(A):
     A=A.lower()

     if(A=='a' or 
        A=='e' or
        A=='i' or
        A=='o' or
        A=='u'):
        return True

     else:
         return False

def main():
    character=str(input("Enter a character : "))    

    Ans=vowel(character)
    if(Ans==True):
         print(character," is vowel")
    else:
        print(character,"is not vowel")

if __name__== "__main__":
    main()           

     