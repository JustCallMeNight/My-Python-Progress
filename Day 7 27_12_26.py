#break / continue
"""
for counter in range(1, 11):
    if counter == 5:
        break
    print(counter)
print ("process ended")

for counter in range(1, 11):
    if counter%2 == 0:
        continue
    print(counter)
print ("process ended")
"""

#แม่สูตรคูณ
number = int(input("Enter number: "))
for i in range(1,13):
    print (number,"x",i,"=",number*i)