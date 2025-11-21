# print("Hello, World!")
                #what is python and how it different from another language
                #Python is a high level interpreted, general-purpose programing langauge that is
                #widely used for web development, data science, artificial intelligence, automation and more

                #what do you mean by Python is integrated language
                #python language is executed line by line by the interpreter,not compiled into machine code beforehand

                #this makes debugging easier but execution slower compared to compile language like C/c++.
# comments

# single line comment

# multi line comment
"""  """

# variables dont
# name = "Alice"
# age = 30

# data types
# name = "Alice" # string
# age = 30 # integer
# is_student = True # boolean
# height = 5.6 # float
# print(type(name), type(age), type(is_student), type(height))
# v = 34j
# print(type(v))# complex number

# # indexing
# a = "Hello"
# print(a[0]) # H
# print(a[1]) # e
# print(a[2]) # l
# print(a[3]) # l
# print(a[4]) # o
# print(a[-1]) # o
# print(a[-2]) # l        
# print(a[-3]) # l
# print(a[-4]) # e    

# slicing

# a = "Hello, World!"
# print(a[0:5]) # Hello
# print(a[7:12]) # World
# print(a[:5]) # Hello
# print(a[7:]) # World!
# print(a[-6:-1]) # World

# type conversion

# x = 5 # int
# x = float(x) # convert to float
# print(x, type(x))
# y = 2.5 # float
# z = 1 + 2j # complex

# y = int(y) # convert to int
# # print(y, type(y))
# z = 1 + 2j # complex
# z = int(z) # convert to float
# print(z, type(z)) # error

# falsy values in Python
# Falsy values are values that evaluate to False in a boolean context.
# Some examples of falsy values in Python are:
# - None
# - False
# - 0 (zero)
# - 0.0 (zero float)
# - "" (empty string)
# - [] (empty list)
# - {} (empty dictionary)
# - set() (empty set)

# output
# name = "alok"
# age = 25

# print(f"my name is {name} and my age is {age}")

# input
# name = input("Enter your name: ")
# age = input("Enter your age: ")
# print(f"my name is {name} and my age is {age}")

# # operators
# a = 5
# b = 10
# c = a + b # 15
# print(c)
# c = a - b # -5
# print(c)
# c = a * b # 50
# print(c)
# c = a / b # 0.5
# print(c)
# c = a % b # 5
# print(c)
# c = a ** b # 9765625
# print(c)
# c = a // b # 0 floor division
# print(c)

# python follow bodmas rule


# assignment operators

# a=20

# compound assignment operators

# a= 20
# a = a+20 # 40
# a = a+40 # 80
# print(a)
# a += 20 # 40
# a += 40 # 80
# print(a)
# a -= 20 # 0
# print(a)
# a *= 2 # 40
# print(a)
# a /= 2 # 20.0
# print(a)
# a %= 3 # 2.0
# print(a)
# a **= 3 # 8.0
# print(a)
# a //= 3 # 2.0
# print(a)

# comparison operators >, <, >=, <=, ==, !=
# a = 5
# b = 10
# print(a > b) # False
# print(a < b) # True
# print(a >= b) # False
# print(a <= b) # True
# print(a == b) # False
# print(a != b) # True

# print (ord('a')) # 97 ASCII value
# print (ord('A')) # 65
# print (chr(97)) # a
# print (chr(65)) # A

# logical operators and, or, not
# print(True and True) # True
# print(True and False) # False
# print(False and False) # False
# print(True or True) # True
# print(True or False) # True
# print(False or False) # False
# print(not True) # False
# print(not False) # True

# identity operators is, is not
# a = 5
# b = 10
# c = a
# print(a is b) # False
# print(a is c) # True  
# print(a is not b) # True
# print(a is not c) # False
# print(id(a), id(b), id(c)) # memory address
# membership operators in, not in
# a = "Hello, World!"
# print("H" in a) # True
# print("h" in a) # False
# print("Hello" in a) # True
# print("hello" in a) # False
# print("H" not in a) # False
# print("h" not in a) # True
# print("Hello" not in a) # False
# print("hello" not in a) # True

# precedence of operators
# 1. Parentheses ()
# 2. Exponentiation (**)
# 3. Multiplication (*), Division (/), Floor Division (//), Modulus (%)
# 4. Addition (+), Subtraction (-)  

# if else statements
# age = int(input("Enter your age: "))
# if age >= 18: # condition
#     print("You are an adult.") # if block
# else:
#     print("You are not an adult.") # else block
# print("You are an adult." if age >= 18 else "You are not an adult.") # ternary operator

# nested if else
# age = int(input("Enter your age: "))
# if age >= 18: # condition
#     print("You are an adult.") # if block
# else:
#     print("You are not an adult.") # else block
#     if age >= 13:
# #         print("You are a teenager.")

# elif 

# age = int(input("Enter your age: "))
# if age < 0:   
#     print("Invalid age.")
# elif age <= 12:
#     print("You are a child.") # elif block
# elif age <= 19:
#     print("You are a teenager.") # elif block
# else:
#     print("You are an adult.") # else block

# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))

# if num1 > num2:
#     print(f"{num1} is greater than {num2}")
# elif num1 < num2:
#     print(f"{num1} is less than {num2}")
# else:
#     print(f"{num1} is equal to {num2}")

# gen = input("please tell your gender: M/F: ")
# if gen == 'M' or gen == 'm':
#     print("You are male.")
# elif gen == 'F' or gen == 'f':
#     print("You are female.")
# else:
#     print("Invalid input.")

# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print(f"{num} is even.")
# else:
#     print(f"{num} is odd.")

# year = int(input("Enter a year: "))
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(f"{year} is a leap year.")

# temp = int(input("Enter temperature in degree celsius: "))
# if temp < 0:
#     print("Freezing weather")
# elif 0 <= temp < 10:
#     print("Very cold weather")
# elif 10 <= temp < 20:
#     print("Cold weather")
# elif 20 <= temp < 30:
#     print("Normal temperature")
# elif 30 <= temp < 40:
#     print("Hot weather")
# else:
#     print("Very hot weather")

# loops
# for i in range(5): # 0, 1, 2, 3, 4
#     print(i)
#             # start, stop, step
#     a = range(1, 20, 2) # 1, 3, 5, 7, 9, 11, 13, 15, 17, 19
#     for i in a:
#         print(i)

# for i in range(5, 0, -1): # 5, 4, 3, 2, 1
#     print(i)

# for i in range(1, 11):
#     print(f"5 x {i} = {5*i}") # multiplication table of 5

# n = int(input("Enter a number: "))
# for i in range(n,(n*10)+1,n):
#     print(i)

# a = "Hello"
# for i in a:
#     print(i)# H e l l o
#     print (len(a)) # 5

# break and continue
# for i in range(10):
#     if i == 5:
#         break
#     print(i)

# for i in range(10):
#     if i == 5:
#         continue
#     print(i)

# Accept an int and print hello world n times

# n = int(input("Enter a number: "))
# for i in range(n):
#     print("Hello, World!")

# print natural numbers
# n = int(input("Enter a number: "))
# for i in range(1, n+1):
#     print(i)

# reverse for loop
# n = int(input("Enter a number: "))
# for i in range(n, 0, -1):
#     print(i)

# take a num as input and print its multiplication table
# n = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(f"{n} x {i} = {n*i}")

# sum upto n terms
# n = int(input("Enter a number: "))
# sum = 0   
# for i in range(1, n+1):
#     sum += i
# print(f"Sum of first {n} natural numbers is: {sum}")

# factorial of a number
# n = int(input("Enter a number: "))
# factorial = 1
# for i in range(1, n+1):
#     factorial *= i
# print(f"Factorial of {n} is: {factorial}")

# print the sum of all even and odd numbers in range separately
# n = int(input("Enter a number: "))
# even_sum = 0
# odd_sum = 0
# for i in range(1, n+1):
#     if i % 2 == 0:
#         even_sum += i
#     else:
#         odd_sum += i
# print(f"Sum of even numbers from 1 to {n} is: {even_sum}")
# print(f"Sum of odd numbers from 1 to {n} is: {odd_sum}")

# print all the factors of a number
# n = int(input("Enter a number: "))
# print(f"Factors of {n} are: ", end="")
# for i in range(1, n+1):
#     if n % i == 0:
#         print(i, end=" ")

# accept a number and check if it is perfect or not . A number whose sum of factors is equal to the number itself Ex -6 = 1 2 3 =6
# n = int(input("Enter a number: "))
# sum_of_factors = 0
# for i in range(1, n):
#     if n % i == 0:
#         sum_of_factors += i
# if sum_of_factors == n:
#     print(f"{n} is a perfect number.")
# else:
#     print(f"{n} is not a perfect number.")

# # accept a number and check if it is prime or not
# n = int(input("Enter a number: "))
# is_prime = True
# for i in range(2, int(n**0.5) + 1):
#     if n % i == 0:
#         is_prime = False
#         break
# if is_prime and n > 1:
#     print(f"{n} is a prime number.")
# else:
#     print(f"{n} is not a prime number.")


# n = int(input("Enter a number: "))
# count = 0
# for i in range(1, n+1):
#     if n % i == 0:
#         count += 1
# if count == 2:
#     print(f"{n} is a prime number.")
# else:
#     print(f"{n} is not a prime number.")

# reverse a string without using builtin functions
# s = input("Enter a string: ")
# reversed_s = ""
# for i in range(len(s)-1, -1, -1):
#     reversed_s += s[i]
# print(f"Reversed string is: {reversed_s}")

# a = "Hello, World!" 
# b = ""
# for i in range(len(a)-1, -1, -1):
#     b += a[i]
# print(b)

# check palindrome or not 
# s = input("Enter a string: ")
# r = ""
# for i in range(len(s)-1, -1, -1):
#     r += s[i]
# if s == r:
#     print(f"{s} is a palindrome.")    
# else:
#     print(f"{s} is not a palindrome.")

# count alphabets, digits and special characters in a string
# a = "asdfg12345@#$%!^&"
# chr = 0 
# dig = 0 
# spchr = 0

# for i in a:
#     if (i.isalpha()):
#         chr += 1
#     elif (i.isdigit()):
#         dig += 1
#     else:
#         spchr += 1

# print(f"Number of alphabets: {chr}")
# print(f"Number of digits: {dig}")
# print(f"Number of special characters: {spchr}")

# while loop
# a =1
# while a <= 10:
#     print(a)
#     a += 1

#separate each digit of a number and print it on the new line
# n = int(input("Enter a number: "))
# while n > 0:
#     digit = n % 10
#     print(digit)
#     n //= 10

# accept a num and print its reverse
# n = int(input("Enter a number: "))
# rev = 0
# while n > 0:
#     rev = rev * 10 + n % 10
#     n //= 10
# print(f"Reversed number is: {rev}")

# accept a num and check if it is palindrome or not
# n = int(input("Enter a number: "))
# rev = 0
# while n > 0:
#     rev = rev * 10 + n % 10
#     n //= 10
# # if rev == n:
# #     print(f"{n} is a palindrome.")
# # else:
# #     print(f"{n} is not a palindrome.")

# # creat a random number guessing game
#         # import random
#         # number = random.randint(1, 100)
#         # attempts = 0
#         # while True:
#         #     guess = int(input("Enter your guess (1-100): "))
#         #     attempts += 1
#         #     if guess < number:
#         #         print("Too low!")
#         #     elif guess > number:
#         #         print("Too high!")
#         #     else:
#         #         print(f"Congratulations! You guessed the number in {attempts} attempts.")
#         #         break

# import random

# num = random.randint(1, 10)

# tries = 0

# while True:

#     guess = int(input("Enter your guess (1-10): "))
#     if guess == num:
#         tries += 1
#         print("Congratulations! You guessed the number.")
#         break
#     elif guess < num:
#         tries += 1
#         print("Too low!")
#     elif guess > num:
#         tries += 1
# #         print("Too high!")
# #     else:
# #         tries += 1

# # functions
# def hello():
#     print("Hello, World!")

# def add(a, b):
#     return a + b

# def subtract(a, b):
#     return a - b

# hello()
# print(add(5, 10))
# print(subtract(10, 5))

# def sum(a, b):
#     print(f"The sum of your numbers is {a+b}")
# sum(5, 10)     // positional arguments

# def hello(name,age):
#     print(f"Hello, {name}. You are {age} years old.")
#     hello("Alice", 30) # positional arguments
#     hello(age=30, name="Alice") # keyword arguments

#     def sum (a, b=34): # default arguments
#         return a + b
#     print(sum(5)) # 39

# def pallindrome(s):
#     r = ""
#     for i in range(len(s)-1, -1, -1):
#         r += s[i]
#     if s == r:
#         return True
#     else:
#         return False
# print(pallindrome("madam")) # True
# print(pallindrome("hello")) # False

# List

# a = [1, 2, 3, 4, 5, True, False, "Hello", 5.6]  traversing
# print(a[0])
# print(a[1:5:2]) # [2, 4]
# print(a[-1])

# # list traversing
# a = [1, 2, 3, 4, 5]
# # for i in range(len(a)):
# #     print(a[i])
# a.append(12) #add value at last
# a.reverse() #reverse list
# a.insert(1,8) #add value at specific index
# a.extend(12.13,13,14) # add multiple value at last
# a.remove(2) # remove the number as input only first same number
# a.pop(1) #remove index that was given
# a.index(4) #find index of value
# a.sort() #sort an array
# b = a.copy() #create an array
# print(a)

l =[-32,12,43,-56,97]

# for i in l:
#   if i >= 0:
#     print(i)

#     print('negative elements are')

#     for i in l:
#       if i < 0:
#         print(i)

# mean of list



# sum = 0
# for i in l:
#     sum = sum + i
#     print (sum/len(l))

# # greateest number

# largest = l[0]
# index = 0

# for i in l:
#     if l[i] > largest:
#         largest = l[i]
#         index = i 

# print(f"your largest number is {largest} at index {index}")

# second largest


# largest = l[0]
# sec_largest = l[0]

# for i in l:
#     if i> largest:
#         sec_largest = largest
#         largest =i
#     elif i> sec_largest:
#         sec_largest = i

#         print (sec_largest, largest)

#         # check if list is sorted or not

# a = [12, 123, 34, 65, 43]

# for i in range(len(a)):
#     if a[i] < a[i+1]:
#         continue
#     else:
#         print("your list is not sorted ")
#         break
# else:
#     print("sorted")    

#########  tuple  (),

# a = (1,2,3,4,5,4,5.5)

# for  i in range(len(a)):

#   print(a[i]) 

#### traversing

# index = a.index(3) #find index
# print(index)
# count = a.count(5) # count  occurence

a,b,c = (1,2,3)
print(a)



# # reverse a string using inbuit function
# str = input("Enter a string:")
# rev = "".join(reversed(str))
# print(rev)

# # reverse a string in a array
# str = input("Enter a string:")
# arr = list(str)
# rev = ""
# for i in range(len(arr)-1, -1, -1):
#     rev += arr[i]
# print(rev)

# palindrome
# str = input("Enter a string:")
# rev = "".join(reversed(str))
# if str == rev:
#     print("Palindrome")
# else:
#     print("Not a palindrome")
def is_pallindrome(s):
    rev = "".join(reversed(s))
    return s == rev