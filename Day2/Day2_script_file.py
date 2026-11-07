num=input("How many data: \n")
count=int(num)
number=range(1, count+1)

for i in number:
    weight=input("Yout weight in KG: \n")
    height=input("Your height in Meter: \n")
    w=float(weight)
    h=float(height)

    bmi=w/(h**2)
    
    print("A person with"+str(w)+"KG Weight and "+ str(h)+"Meteter height has a BMI of: "+str(bmi))
    if bmi<18.5:
        print("You are Underweight")
    elif bmi<25:
        print("You are Normal weight")
    else:
        print("You are Overweight")
