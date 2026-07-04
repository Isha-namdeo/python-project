'''names=["harsh","disha","rahul"]
for i, names in enumerate(names):
    print(i,names)

list=["study","code","exercise"]
for i, list in enumerate(list, start=0):
    print(i,list)

num=[10,20,30,40,50,60,70]
count=0
for i, value in enumerate(num):
    count+=1
    print(count)

fruits=["apple","Bananas","grapes","Mangoes","strawberry"]
for i , val in enumerate(fruits):
    if i%2==0:
        print(i,val)'''

veggies=["Tomatao","potatoes","calliflower","cabbage"]
for i, vegg in enumerate(veggies):
    if vegg == "potatoes":
        print('index of potato is',i)

colors=["red","Green","yellow"]
colour_dict=dict(enumerate(colors))
print(colour_dict)


names=[
    "hello",
    "nice",
    "very well"
]
print((enumerate(names)))
for i , name in enumerate(names):
    print(i,name)


subjects=[
    "Maths",
    "biology",
    "physics"
]

'''print(list(enumerate(subjects)))
for index, val in enumerate(subjects):
    print(index,val)

#join(): join iterable into a string 
string=["welcome","dear"]
result= ", ".join(string)
print(result)

list=["banana","apple","grapes"]
combine=":".join(list)
print(combine)

#split(): it used to split the string

text="hello World"
result=text.split(";")
print(result)

name=input("enter full Name")
parts=name.split()
print("first name",parts[0])
print("last name",parts[-1])


email=input("enter emails")
part=email.split("@")
print(part)
print("user_name",part[0])
print("domain",part[1])
print(len(email))
print(type(email))
print(str(email))
print(int(3.5))'''

text="isha"
result=list(text)
print(result)
result=tuple(text)
print(result)
print(set(text))

info={
    "subject": "chemistry"


}
print(dict(info))

value=[2,4,3,1]
result=sorted(value,key=None, reverse=False)
print(result)
print(round(6.78,ndigits=None))
print(min(value))

add=10,12
print(sum(add))