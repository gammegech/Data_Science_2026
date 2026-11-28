num=input("How many data: \n")
count=int(num)
number=range(1, count+1)

for i in number:
    weight=input("Your weighyt in KG: \n")
    height=input("Your height in Meter: \n")
    w=float(weight)
    h=float(height)
    bmi=w/(h**2)

    print("A person with"+str(w)+"KG weight and "+str(h)+"M height has a BMI of: "+str(bmi))
    if bmi<18.5:
        print("You are underweight")
    elif bmi<25:
        print("You are normal weight")
    else:
        print("You are overweight")


# range 
data=range(2,25, 2) # start from 2 and  jump by 2 until 25
for i in data:
    print(i)

data=range(25, 2, -1) # start from 25 and  jump by -1 until 2
for i in data:
    print(i)

for index, i in enumerate(data):
    print()

## data structure

#Tuple
age=(12,25,55)
type(age)
age
age[0]
age[1]
age[2]

age[0]=15 # this will give an error because tuple is immutable

#List 
age=[12,25,55]
age.append(65)
age[0]=222 # modify the first element of the list
del age[1] # delete the second element of the list
age.pop() # remove the last element of the list

#Dictionary is has key and value pair 
dct={"Africa":["Ethiopia", "Kenya", "Uganda"], "Europe":["Germany", "France", "Italy"]} # africa and europe are keys and the countries are values   
dct
dct.keys() # get the keys of the dictionary
dct.values() # get the values of the dictionarys
dct["Africa"] # get the value of the key "Africa"
dct["Europe"] # get the value of the key "Europe"
dct["Asia"]=["China", "Japan", "India"] # add a new key and value pair to the dictionary
dct["Africa"].append("South Africa") # add a new value to the key "Africa"
dct["Europe"].remove("France") # remove a value from the key "Europe"

for continent in dct:
    print(continent, dct[continent]) # print the key and value of the dictionary

data=(["AAU", "AASTU","ASTU"], ("Unity", "Admas", "St.Mary's"))
data[0][0] # get the first element of the first list
data[0][0]="Addis Ababa University" # this will give an error because tuple is immutable
data[0]=["Addis Ababa University", "Addis Ababa Science and Technology University","Adama Science and Technology University"] # this will give an error because tuple is immutable

#Finished
