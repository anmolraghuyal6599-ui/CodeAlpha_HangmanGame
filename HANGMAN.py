import random
import sys
l=["INDIA","MERCEDES","INTERNSHIP","PROGRAMMING","PYTHON"]
x=random.randint(0,len(l)-1)
u=[]
for i in l[x]:
    u.append(i)
P=[]
for i in u:
    P.append(" _ ")
tries=0
print("TOTAL TRIES: 6")
while tries<6:
    guess=str(input("\nGuess The Letter in UPPERCASE: "))
    if len(guess)==1 and guess.isupper() and guess.isalpha():
        if P==u:
            break
        for i,x in enumerate(u):
            if guess==x:
                P[i]=guess
        if P==u:
            print("You Guessed Correctly!")
            for i in P:
                print(i,end=" ")
            sys.exit()
        if guess not in u:
            print("WRONG GUESS")
            print("TRIES USED: ",tries)
            tries=tries+1
        for h in P:
            print(h,end=" ")
    else:
        print("Enter a single UPPERCASE letter (A-Z)")
print("\nYou Ran out of guesses!")
print("\n The Word was ")
for d in u:
    print(d,end=" ")