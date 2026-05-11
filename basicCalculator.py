#Basit hesap makinesi (+, -, *, /)      
#Şunlar olmalı:
#•⁠  ⁠Kullanıcıdan 2 sayı al
#•⁠  ⁠İşlem seçtir (+, -, *, /)
#•⁠  ⁠Sonucu yazdır
#Eğer yapabilirsen:
#⁠  ⁠İşlem bittikten sonra tekrar çalışabilsin (loop ile)


while True:
     print("please enter two numbers to do operations")
     number1 = int(input("please enter number1:"))
     number2 = int(input("please enter number2:"))
     operation = input("please enter the operation you want to do:+, -, *, / :")
     if operation not in ["+", "-", "*", "/"]:
        print("Invalid operation. Please enter only +, -, *, /")
        continue
     
     if operation == "+":
      def add(number1,number2):
        return number1 + number2
      print("the sum of the numbers is: " + str(add(number1,number2)))

         

     elif operation == "-":
       def substract(number1,number2):
        return number1 - number2
       print("the difference of the numbers is: " + str(substract(number1,number2)))
     
     

     elif operation == "*":  
      def multiply(number1,number2):
       return number1 * number2
      print("the product of the numbers is: " + str(multiply(number1,number2)))
     
      

     elif operation == "/": 
      def divide(number1,number2):
        if number2 != 0:
          return number1 / number2
        else:
          return "Error: Division by zero is not allowed."
        print("the quotient of the numbers is: " + str(divide(number1,number2)))

     answer = input("Do you want to do another operation? (yes/no):")
     if answer == "no":
        print("Goodbye:()")
        break
       

    