import string
list=[]
sentence=input("Enter your sentence")
for i in sentence:
    if i.isnumeric():
        if not i in list:
            list.append(i)
print(list)
if len(list)==10:
    print("It's a pangram")
else:
    print("It's not a pangram")