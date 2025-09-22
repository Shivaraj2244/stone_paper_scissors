"""
stone=0
paper=1
scr=-1
"""
import random
n=[-1,0,1]
computer=random.choice(n)
you=input("Enter your choice(stone/paper/scr):").strip().lower()

youdict={
    "stone":0,
    "paper":1,
    "scr":-1
}
computerdict={
    0:"stone",1:"paper",-1:"scr"
}
if you not in youdict:
    print("Invalid choice")
else:
    younum=youdict[you]
    print(f"you chose:{computerdict[younum]}")
    print(f"computer chose:{computerdict[computer]}")
    if computer==0 and younum==1:
        print("you win")
    elif computer==0 and younum==-1:
        print("computer win")
    elif computer==1 and younum==-1:
        print("you win")
    elif computer==1 and younum==0:
        print("computer win")
    elif computer==-1 and younum==0:
        print("you win")
    elif computer==-1 and younum==1:
        print("computer win")
    elif computer==1 and younum==1:
        print("Draw")
    elif computer==0 and younum==0:
        print("Draw")
    elif computer==-1 and younum==-1:
        print("Draw")
    else:
        print("something went wrong")

    