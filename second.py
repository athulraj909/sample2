# print(10+5)
# print(10-5)
# print(10*5)
# print(10/5)
# print(50%5)  #Modulus 
# print(15//5)  #Floor Division
# print(2**4)



# a = 5

# a += 5    #--->  a = a + 5
# a -= 5    #--->  a = a - 5
# a *= 5    #--->  a = a * 5
# a /= 5    #--->  a = a / 5
# a %= 5    #--->  a = a % 5
# a //= 5    #--->  a = a // 5
# a **= 5    #--->  a = a ** 5

# print(a)

# age = 20

# print(age > 21)
# print(age < 21)
# print(age == 21)
# print(age != 21)
# print(age >= 21)
# print(age <= 21)


# age = 20

# student = True

# print(age > 30 and student)


# 0      0  - False
# 0      1  - False
# 1      0   - False
# 1      1   - True



# age = 20

# student = True

# print(age > 30 or student)

# 0  0  - False
# 0  1  - True
# 1  0  - True
# 1  1  - True



# student = True

# print(not student)



# my_list = [1,2,3,4]

# # print(10 in my_list)
# print(1 not in my_list)



# a = [1,2,3]

# b = a 

# c = [1,2,3]

# # print(a is not b)
# # 
# print(a is not c)



# a,b,c = 1,2,"hello"

# print(a)
# print(b)
# print(c)


# a,b = 10,20

# a,b = b,a

# print(a)
# print(b)

# c=a
# a=b
# b=c

# person = ("John", "Doe", 30)

# firstname, lastname, age = person

# print(firstname)
# print(lastname)
# print(age)


# int
a = 10

# float
b = 10.5

# string
c = "Hello world"
# print(len(c))
# print(c[0:10:2])
# print(c[:])
# print(c[0])
# print(c[-1])
# print(c[0:5])
# print(c[5:])

# boolean
d = True

# list
e = [1,2,3,"apple",[1,2,3]]
# print(e[4][0:2])


# tuple
f = (1,2,3,"apple",[1,2,3],(1,2,3))

# set
g = {1,2,3,"apple"}
f = set((1,2,3,"apple"))
# for i in f:
#     print(i)



# dictionary
h = {"name" : "John","age" : 30}
# print(h["name"])




# if condition:
#     block of body

# age = 10

# if age<12:
#     print("it is true")
# else:
#     print("it is false")
# print("done")


# a =10

# if a%2==0:
#     print("even")
# else:
#     print("odd")


# score  = 85
# if score >= 90:
#     print("A")
# elif score >= 80:
#     print("B")
# elif score >= 70:
#     print("C")
# else:
#     print("D")

# age = 20
# citizen = True
# if age >=18: 
#     if citizen:
#         print("eligible")
#     else:
#         print("not eligible")
# else:
#     if citizen:
#         print("eligible")
#     else:
#         print("not eligible")


# for item in sequence:
#     code to execute each item


# fruits = ["apple","banana","cherry"]
# for i in fruits:
#     print(i)

# name = "Python"
# for i in name:
#     print(i,end=" ")


# person = {"name":"John","age":30,"city":"New York"  }
# for i in person:
#     print(person[i])

# for key,value in person.items():
#     print(key,":",value)


# for i in range(5):
#     print(i)

# for i in range(2,6):
#     print(i)

# for i in range(1,10,2):
#     print(i)

# for i in range(1,6):
#     print(f"Count : {i}")

# for i in range(10,0,-1):
#     print(i)

# matrix = [[1,2,3],[4,5,6],[7,8,9]]
# for i in matrix:
#     for j in i:
#         print(j,end=" ")
#     print()

# n=5
# for i in range(0,n):
#     for j in range(0,i+1):
#         print("*",end=" ")
#     print()




# for i in range(0,10):
#     if i==5:
#         break
#     print(i)


# for i in range(0,10):
#     if i==5:
#         continue
#     print(i)


# i=0
# for i in range(0,5):
#     pass
# print(i)



# i = 0
# while i<5:
#     print(i)
#     i+=1


# while condition:
#     code to execute


# while True:

#     print("1 . Add")
#     print("2 . Subtract")
#     print("3 . Multiply")
#     print("4 . Divide")
#     print("5 . Exit")

#     choice = int(input("Enter your choice : "))

#     a = int(input("Enter first number : "))
#     b = int(input("Enter second number : "))

#     if choice == 1:
#         print(f"{a} + {b} = {a+b}")

#     elif choice == 2:
#         print(f"{a} - {b} = {a-b}")

#     elif choice == 3:
#         print(f"{a} * {b} = {a*b}")

#     elif choice == 4:
#         if b==0:
#             print("Cannot divide by zero")
#         else:
#             print(f"{a} / {b} = {a/b}")

#     elif choice == 5:
#         break

#     elif choice >5:
#         print("Invalid choice")


# row =1
# while row <= 3:
#     col = 1
#     while col <= 3:
#         print(f"({row}, {col})",end=" ")
#         col+=1
#     print()
#     row+=1


# i = 1
# while i<=10:
#     if i == 5:
#         break
#     print(i)
#     i+=1

# i = 1
# while i<=5:
#     if i ==3:
#         i+=1
#         continue
#     print(i)
#     i+=1

items  = [1,2,3,4,5]
for i in items:
    if i == 3:
        print("Item Is Found")
        break
else:
    print("Item Is Not Found")


a = 123
# i=0
# while a>0:
#     a = a//10
#     i=i+1
# print(i)
# b = len(str(a))
# print(b)
# print(type(a))


# i = 1
# while i <= 5:
#     if i == 3:
#         break
#     print(i)
#     i += 1
# else:
#     print("successfuly loop completed")

# a = "system"
# b = len(a)

# i = 0
# while i < b:
#     print(a[i])
#     i += 1