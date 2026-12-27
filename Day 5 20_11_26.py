#day 5 and, or, not
"""
username=input("please enter your username:")
password=input("please enter your password:")

if username == "Susan" and password=="qwerty":
    print("succesfully sign in")
else:
    print("username or password is incorrect")


if username == "Susan" or password=="qwerty":
    print("succesfully sign in")
else:
    print("username or password is incorrect")


if not username == "Susan":
    print("succesfully sign in")
else:
    print("username is incorrect")
"""

#simple Grade calculator
score=int(input("please entyer your score:"))
grade= None
if score>=80 and score<=100:
    grade="A"
elif score>=70 and score<=79:
    grade="B"
elif score>=60 and score<=69:
    grade="c"
elif score >=50 and score<=59:
    grade="D"
elif score <50 and score>=0:
    grade="F"
else:
    grade="N (Invalid)"

print ("your grade is:",grade)