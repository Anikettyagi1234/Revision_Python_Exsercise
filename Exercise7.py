name1 = input("Enter a first_name = ")
name2 = input("Enter a Second_name = ")
combin_names = name1 + name2.lower()
t = combin_names.count("t")
r = combin_names.count("r")
u = combin_names.count("u")
e = combin_names.count("e")

sum1 = t+r+u+e

l= combin_names.count("l")
o= combin_names.count("o")
v= combin_names.count("v")
e= combin_names.count("e")

sum2 = l+o+v+e

score = int(str(sum1+sum2))
print("love is possible" if (score<10) or (score>90) else score )
if (score >=40) or (score<=50):
    print("YOu are already in love ")
