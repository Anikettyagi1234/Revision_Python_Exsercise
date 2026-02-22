h = int(input("How much Enter a Heigths = "))
heigth = []
for i in range (0, h):
    a = int(input("Enter a heigth (in metre) = "))
    heigth.append(a)
    i +=1
total_heigth = 0
for e in heigth:
    total_heigth += e
print(total_heigth)

total_student = 0
for s in heigth:
    total_student += s

print(total_student)

print(f"total_average = {round(total_heigth/total_student)}")


