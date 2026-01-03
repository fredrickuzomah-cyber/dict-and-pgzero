import string
list=[]
sentence=input("Enter your sentence").lower()
for i in sentence:
    if i.isalpha():
        if not i in list:
            list.append(i)
print(list)
if len(list)==26:
    print("It's a pangram")
else:
    print("It's not a pangram")

#panagram using dictionary
alphabet={}
for i in string.ascii_lowercase:
    alphabet[i]=0
print(alphabet)
for i in sentence:
    if i in alphabet:
        alphabet[i]+=1
print(alphabet)
count=0
for i in alphabet:
    if alphabet[i]>0:
        count=count+1
if count==26:
    print("It's a panagram")
else:
    print("It's not a panagram")