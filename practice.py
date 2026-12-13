# num = (22,34,53,46,24,12,78,24,75,11,43,56,78)

# i = int(input("Enter the no :"))
# for n in num :
#     if n == i :
#         print(i, "is found")
#         continue
#     print(n)


# a = int(input("Enter the a :"))
# b = int(input("Enter the b :"))

# print(a + b)
# print(a - b)
# print(a % b)
# print(a / b)
 


# def name( a, b ) :
#     c = a + b 
#     return c
# a = int(input("Enter the a :"))
# b = int(input("Enter the b :"))

# print(name(a, b))

# cities = ["Delhi", "Mumbai", "Chennai", "Kolkata", "Bangalore"]

# def city_len (list) :
#     for city in list :
#         print(city , end = " ")

# city_len(cities)

# a = int(input("Enter the a :"))

# if a == 0 or a == 1 :
#     print("Neither prime nor composite")

# else :
#     print("Prime numbers between 1 and", a, "are :")
#     for num in range(2, a + 1) :    
#         prime = True
#         for i in range(2, num) :
#             if num % i == 0 :
#                 prime = False
#                 break
#         if prime :
#             print(num, end = " ")  

# fruits = ["Apple", "Banana", "Cherry", "Date", "Elderberry", "Tomato", "Grapes", "Mango", "Peach", "Pear"]

# def list_print( list , idx = 0) :
#     if len(list) == idx :
#         return
#     print(list[idx])
#     list_print(list, idx + 1)

# list_print(fruits)

# n = int(input("Enter the result score :"))

# if n >= 90 :
#     print("Pass A+")
#     if n > 95 :
#         print("good score",n)
#         for i in range(1 , 10 ,1) :
#             print(i, "Good score")

# elif n >= 80 :
#     print("Pass A")

# elif n >= 70 :
#     print("Pass B+")

# elif n >= 60 :
#     print("Pass B")

# elif n >= 50 :
#     print("Pass C+")

# elif n >= 40 :
#     print("Pass C")

# elif n >= 30 :
#     print("Pass")

# else :
#     print("Fail..!!")

# name , age , roll = input("Enter the name , age , and roll no :").split(",") 

# print("Name :", name ,)
# print("Age :", age) 
# print("Roll No :", roll)


# f  = open("sample.txt" , "a") 
# data = f.write(" This is a sample text file. It contains some sample data for testing purposes.")
# print(data)
# f.close()


# def name (list) :
#     for i in list :
        
#         if i == n  or i.lower() == n.lower() :
#             print(n,"is found")
#             break
#         else :
#             print(n,"is not found")
# n = input("Enter the name to search : ")
# name(["Apple", "Banana", "Cherry", "Date", "Elderberry", "Tomato", "Grapes", "Mango", "Peach", "Pear"])



# name = "Hello, World!"
# nam = name.upper()
# num = name.lower()
# print(nam)


# n =  10 
# i = 0 
# while n >=i :
#     print(i)
#     i += 1


fruits=["Apple", "Banana", "Cherry", "Date", "Elderberry", "Tomato", "Grapes", "Mango", "Peach", "Pear"]

def list_print(list, idx = 0) :
    while idx > len(list) :
        print(list[idx])
        idx -= 1

list_print(fruits)
