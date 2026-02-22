weigth =float(input("Enter a weigth(in Kg) = "))
heigth =float(input("Enter  a heigth(in meter) = "))
new_weigth = int(weigth)
new_heigth = int(heigth)
BMI = round(((new_weigth)/(new_heigth)*2),2)
print(f"Your BMI is = {BMI}") 
if BMI <= 18.5:
    print(f"Your BMI is {BMI}, Under_weigth ")
elif(18.5 < BMI < 24.9):
    print(f"YOur BMI is {BMI},  Normal_Weigth ")

elif(24.9 < BMI < 29.9):
    print(f"YOur BMI is {BMI},  over_Weigth ")
elif (BMI>30):
    print(f"Your BMI is {BMI} obese ")

