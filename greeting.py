import datetime
ch= datetime.datetime.now().hour

hi=input("Hello? \n")
if(hi.lower()=="hello jarvis"):
    print("Hello Jisan!")
    if(5<=ch<12):
        print("Good morning!")
    elif(12<=ch<5):
        print("Good evening!")
    else:
        print("Goodnight")
else:
    print("welcome!")

    