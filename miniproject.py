# BMI

name = input ("enter your name: ")

age = int(input("enter your age: "))

hight = float(input("enter your hight: "))

weight = float(input("enter your weight: "))

hight = hight / 100 

BMI = weight / (hight ** 2)

print("your bmi is", BMI)

if BMI > 0:

    if BMI <= 16:

        print("you are serve thinness")

    elif BMI > 17 and BMI <= 19:

        print("your mild thinness")

    elif BMI > 19 and BMI <= 25:

        print("your normal")

    elif BMI > 25 and BMI <= 30:

        print("your are obese class 1")

    elif BMI > 30 and BMI <= 35:

        print("your are overweight ")

    elif BMI > 35 and BMI <= 35:

        print("you are obese class 1")

    elif BMI > 35 and BMI <= 40:

        print("your are obese class 11")

    else:

        print("you are obese class 111")

else:

    print("enter current values")


#BMR


name = input("enter the name:")

age = int(input("enter the age:"))

gender = input("male/female")

hight = float("enter  your hight:")

weight = float("enter your weight:")

if gender == "male":

    BMR =((10*weight)+(6.25*hight)-(5*age)+5)

    print(f"your BMR is:",BMR)

elif gender == "female" :

    BMR =((10*weight)+(6.25*hight)-161)

    print(f"your BRM is",BMR)

else:

    print("plase currect values")



#RMR

name = input("enter the name:")

age = int(input("enter the age:"))

gender = input("male/female")

hight = float("enter  your hight:")

weight = float("enter your weight:")

if gender == "male":
 
    RMR =((10*weight)+(6.25*hight)-(5*age)+5)

    print(f"your RMR is:",RMR)

elif gender == "female" :

    RMR =((10*weight)+(6.25*hight)-161)

    print(f"your RMR is",RMR)

else:

    print("plase currect values")

