

# for x in range(5):
#     print("Hello, World!")
#     print(x)

# for x in range(10, 21):
#     print(x)

# sum=0
# for x in range(10, 21):
#     sum=sum+x
# print("Sum = ",sum)


# for x in range(10, 21, 2):
#     print(x)

# for x in range(11, 21, 2):
#     print(x)


# Lists
# student_list=["Neha", "Amit", "John", "Seema"]
#print(student_list)
#student_list[2]= "Janvi"
#print(student_list[2])

# for student in student_list:
#     print(student)

# employee_list=["Omkar", "Amit", "Arjun", "Aryan","Hrishikesh","Yug"]
# print(employee_list)

# for employee in employee_list:
#     print(employee)
# print(employee_list)
# print("Before Adding Rohit")
# print(employee_list)

# print("After Adding Rohit")
# employee_list.append("Rohit")
# print(employee_list)

# print("Removed Omkar")
# employee_list.remove("Omkar")
# del employee_list[1]
# for employee in employee_list:
#     print(employee)

# Table of 5
# for x in range(1,11):
#     print(5*x)



#Vowels in String
# text="Hello, World!"
# vowels="aeiou"
# cnt=0
# for char in text.lower():
#     if char in vowels:
#         cnt=cnt+1
# print("No.of Vowels = ",cnt)


#Append Vowels in List
# text="Hello, World!"
# vowels="aeiou"
# cnt=0
# vowel_list=[]
# for char in text.lower():
#     if char in vowels:
#         vowel_list.append(char)
#         cnt=cnt+1
# print("List of vowels = ",vowel_list)
# print("No. of vowels = ",cnt)


#No duplicate Vowels in List or Only unique vowels
# text="Hello, World!"
# vowels="aeiou"
# cnt=0
# vowel_list=[]
# for char in text.lower():
#     if char in vowels:
#         if char not in vowel_list:
#          vowel_list.append(char)
#          cnt=cnt+1
# print("List of vowels = ",vowel_list)
# print("No. of vowels = ",cnt)


#No divisible by only 5
# num_list=[34,45,90,55,80,12]
# lst_5=[]
# for num in num_list:
#     if num%5==0:
#         lst_5.append(num)
# print(lst_5)

# num_lst=[34,45,45]
# unique_list=list(set(num_lst))
# print(unique_list)

#Leap year
# year_lst=[2000,2001,2002,2003,2004,2005,2006,2007,2008,2024,2026]
# leap_lst=[]
# for year in year_lst:
#     if year%4==0 and year%100!=0 or year%400==0:
#         leap_lst.append(year)
# print(leap_lst)

# Pattern
# for row in range(1,6):
#     for num in range(row):
#         print(num+1,end=" ")
#     print("\n")    

# num=123
# rev_num=0
# while num>0:
#  digit=num%10
#  rev_num=rev_num*10+digit
#  num=num//10

# print("rev no = ",rev_num)

#Check Palindrome
# num= 12321
# rev_num=0
# temp=num
# while num>0:
#  digit=num%10
#  rev_num=rev_num*10+digit
#  num=num//10

# if rev_num == temp:
#    print("Palindrome")
# else:
#   print("Not Palindrome")


# x=int(input("Enter Number"))
# sum=0
# for x in range(1, x):
#     sum=sum+x
# print("Sum = ",sum)

# num_list=[45,70,86,90,12]
# largest=num_list[0]

# for num in num_list:
#     if num>largest:
#         largest=num
# print("Largest of list = ",largest)


# Even Odd count
# lst=[1,2,3,4,5,6,7,8,9,10]
# cnt=0
# for num in lst:
#     if num%2==0:
#         even=num
#     else:
#         odd=num
#         cnt=cnt+1
# print("Even = ",cnt)
# print("Odd = ",cnt)



# def addition(num1,num2):
#     add=num1+num2
#     print("Result = ",add)

# def subtraction(num1,num2):
#     sub=num1-num2
#     print("Result = ",sub)




# x=int(input("Enter temprature in Fahrenhiet"))
# def Tempconvert(x):
#     celcius=(x-32)*5/9
#     print("Temprature in Celcius: ",celcius)

# Tempconvert(x)



# r=int(input("Enter Radius"))
# def Area_c(r):
#     area=3.14*r*r
#     print("Area= ",area)

# Area_c(r)


# p=(int(input("Enter P:")))
# t=(int(input("Enter T:")))
# def SI_amt(p,t,r=5):
#     si=p*r*t/100
#     print("Simple Interest = ",si)

# SI_amt(p,t)
