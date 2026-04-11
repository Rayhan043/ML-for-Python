#take 2 number and add the last digit of the those 2 number , need to mod with 10
#input== 12 and 13 
#output== 5

a = int(input("Take number for a ="))
b = int(input("Take number for b ="))

sum = (a % 10) + (b % 10)

print(sum)