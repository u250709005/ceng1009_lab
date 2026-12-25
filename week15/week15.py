# def divide(a,b):
#     try:
#         print("Başlıyor")
#         result = a/b
#         print("sonuç:",result)
#     except ZeroDivisionError:
#         print("Division by zero")
#     print("progress finished")
#
# divide(10,4)
# divide(10,0)

# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print("This number is not positive.")
#         except ValueError:
#             print(text, "is not an integer.")
#
# number = readposint()
# print("Your number is ", number)
#
# def calculate(text):
#     parts = text.split()
#
#     if len(parts) != 3:
#         return "wrong expression"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             return a + b
#         elif op == "-":
#             return a - b
#         elif op == "*":
#             return a * b
#         elif op == "/":
#             return a / b
#         else:
#             return "wrong operator"
#     except ValueError:
#         return "Its not a number"
#     except ZeroDivisionError:
#         return "You can't divide by zero"
#
# while True:
#     text = input("operation(to quit press q:")
#     if text == "q":
#         break
#     print(calculate(text))

# def process(data,index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Index out of range")
#     except ZeroDivisionError:
#         print("You can't divide by zero")
#     else:
#         print("result", result)
#     finally:
#         print("closing")
# numbs = [4,0,5]
# process(numbs,0)
# process(numbs,1)
# process(numbs,7)
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
# def totalCost(prices,cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity = int(cart[item])
#             total = quantity * prices[item]
#         except ValueError:
#             print("Its invalid for item",item)
#         except KeyError:
#             print("There is no any",item)
#     return total
#
# print("total cost is",totalCost(prices,cart))





