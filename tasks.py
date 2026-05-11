#⁠ ⁠Kullanıcıdan sayı alıp tek mi çift mi olduğunu yazdır  
num = int (input("enter your number:"))
if  num % 2 == 0:
    print("your number is: " + str (num )+ " and your number is even")
else:
    print("your number is: " + str(num)  + " and your number is odd")
#########################################

# 3 sayı alıp en büyüğünü bul 
print("please enter 3 numbers to find the largest one")
num1=int(input("please enter num1:"))
num2=int(input("please enter num2:"))
num3=int(input("please enter num3:"))
if num1 >= num2 and num1>= num3:
    print("largest number is: " + str(num1))
elif  num2>num1 and num2>= num3:
    print("largest number is: " + str(num2))
else:
    print("largest number is: " + str(num3))

###########################################

# 1 den 100 e kadar olan sayıları yazdır
for i in range(1,101):
    print(i)

##################################

# 1 den 100 e kadar olan çift sayıları yazdır
for x in range(1,101):
    if x % 2 == 0:
     print(x)

#################################

# Kullanıcıdan isim alıp 5 kere yazdır
name= input("please enter your name:")
i=1
while i<6:
    print(name)
    i+=1
###########################################
