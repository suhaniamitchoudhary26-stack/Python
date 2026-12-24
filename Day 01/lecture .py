# print fuction is used to print the output on the screen
print("Hello, World!")
#output: Hello, World!

#difference between print("10 + 20") and print(10 + 20)
print("Hello") #output: Hello
print("Python") #output: Python
print(10 + 20) #output: 30
print("10 + 20") #output: 10 + 20

#printing variables and updating it
name = "Suhani"
age = 19
print(name) #output: Suhani
print("name") #output: name
print(age) #output: 19
age = 20
print(age) #output: 20
print("age") #output: age
print(age + 5) #output: 25

#data types
name = "Suhani" #data type: string
age = 19 #data types: int
cgpa = 8.5 #data types: float
is_student = True #data types: bool

#input
age = input("Enter your age: ")
print(type(age))
#input:19
#output: <class 'str'>

#coversion
age = int(input("Enter your age: ")) #input: 19
print(age + 5) #output: 24
height = float(input("Enter your height: ")) #input: 5.4
print(height) #output: 5.4

#arithmetic
print(17 // 5) #output: 3
print(17 % 5) #output: 2
print(2**4) #output: 16