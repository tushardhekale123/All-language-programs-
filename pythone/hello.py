# print ("hello")


# ch = input ("Enter a character: ")

# if (ch >= 'A' and ch <= 'Z'):
#     print ("Uppercase letter")

# elif (ch >= 'a' and ch <= 'z'):
#     print ("Lowercase letter")

# elif (ch >= '0' and ch <= '9'):
#     print ("Number")
# else:
#     print ("Special character")



# a = int(input("Enter a number: "))
# b = int(input("Enter another number: "))
# c = int(input("Enter a third number: "))
# d = int(input("Enter a fourth number: "))
# e = int(input("Enter a fifth number: "))
# if (a > b and a > c and a > d and a > e):
#     print ("a is the largest number")
# elif (b > a and b > c and b > d and b > e):
#     print ("b is the largest number")   
# elif (c > a and c > b and c > d and c > e):
#     print ("c is the largest number")
# elif (d > a and d > b and d > c and d > e):
#     print ("d is the largest number")
# elif (e > a and e > b and e > c and e > d):
#     print ("e is the largest number")
# elif (a == b and a == c and a == d and a == e):
#     print ("All numbers are equal")


  
# Bill amount calculation based in 10 % Tax

# unit = int(input("Enter the unit: "))

# if (unit <= 100):
#     bill = unit * 2 
#     print ("Bill amount is: ", bill ,"Tax amount is: ", bill * 10 / 100)
    
# elif (unit > 101 and unit < 200):
#     bill = unit * 3 
#     print ("Bill amount is: ", bill ,"Tax amount is: ", bill * 10 / 100)
# elif (unit > 201 and unit < 300):
#     bill = unit * 5 
#     print ("Bill amount is: ", bill ,"Tax amount is: ", bill * 10 / 100)    
# elif (unit > 301 and unit < 400 ):
#     bill = unit * 7
#     print ("Bill amount is: ", bill ,"Tax amount is: ", bill * 10 / 100)
# else: 
#     bill = unit * 8
#     print ("Bill amount is: ", bill ,"Tax amount is: ", bill * 10 / 100)



# Bank ATM transaction simulation

# pin = 22022
# amount = 10000

# user_pin = int(input("Enter your pin: "))
# if user_pin == pin:

#  amount_withdraw = int(input("Enter the amount to withdraw: "))
#  if amount_withdraw <= amount:
#         print ("Transaction successful")
#         print ("Remaining balance is: ", amount - amount_withdraw)

#  elif amount_withdraw > amount:
#     print ("Insufficient balance")




# salary leave deduction calculation

# salary = int(input("Enter your salary: "))
# no_of_leaves = int(input("Enter the number of leaves taken: "))
# deduction = 0.01 * salary
# final_salary = salary - deduction * no_of_leaves
# print ("Final salary is: ", final_salary)



# hsc = int(input("Enter your HSC marks: "))
# cet = int(input("Enter your CET marks: "))

# if (hsc > 60 ):
#     if (cet >= 100):
#         print ("You are eligible for admission")
#     else:
#         print ("You are not eligible for addmission")
# else:
#     print ("You are not eligible for CET")



# employee_age = int(input("Enter your age: "))
# experience = int(input("Enter your experience in years: "))

# if (employee_age >= 25 and employee_age <= 30):
#     if (experience >= 3.5):
#         print ("You are eligible for the increase in salary")
#     else:
#         print ("You are not eligible for the increase in salary")




# print 1 to 10 number 

# for a in range(1, 11):
#      print (a, end = ' ')


#  print 10 table

# for a in range(1, 11):
#     print ("10*",a, "=", 10*a)



# reversr in number

# a = int(input("Enter a number: "))
# for i in range(a,0,-1):
#     print (i)



# for a in range(2, 41 , 2):
#     print (a)



# for a in range(1, 41 , 2):
#     print (a)



# Box pattern printing

# for r in range (1 , 6):
#     for c in range (1 , 6):
#         print ("*", end = ' ')
#     print ()


# r = int(input("Enter the number of rows: "))
# c = int(input("Enter the number of columns: "))
# print ("Box pattern printing")
# for r in range (1 , r + 1):
#     for c in range (1 ,c + 1):
#         print ("*", end  = ' ')
#     print ()




# for r in range (1 , 6):
#     for c in range (1 , r + 1):
#         print ("*", end = ' ')
#     print ()


# for r in range (6 , 0, -1):
#     for c in range (1 , r + 1):
#         print ("*", end = ' ')
#     print ()


# for r in range (1 , 6):
#     for s in range (1 , (6 - r)+ 1 ):
#         print (" ", end = ' ')
#     for c in range (1 , r +1):
#         print ("*", end = ' ')
#     print ()


# for r in range (6 , 0, -1):
#     for s in range (1 , (6 - r)+ 1 ):
#         print (" ", end = ' ')  
#     for c in range (1 , r + 1):
#         print ("*", end = ' ')  
#     print ()



# i =1 
# while (i <= 10):
#     print (i, end = ' ')
#     i += 1 



# r = 1 
# while (r <= 5):
#     c = 1 
#     while (c <= r):
#         print ("*", end = ' ')
#         c += 1
#     print ()
#     r += 1 


# r = 5 
# while (r >= 1):
#     c = 1 
#     while (c <= r):
#         print ("*", end = ' ')
#         c += 1
#     print ()
#     r -= 1


# r = 1 
# while (r <= 5):
#     s =1 
#     while (s <= (5 -r)):
#         print (" ",end = ' ')
#         s += 1 
#     c = 1 
#     while (c <= 2*r - 1):
#         print ("*", end = ' ')
#         c = c + 1
#     print ()
#     r += 1
        


# r = 1 
# while ( r <= 5):
#     s = 1 
#     while (s <= 5 -r ):
#         print (" ",end  =' ')
#         s += 1 
#     c = 1 
#     while (c <= 2*r - 1):
#         print (c, end = ' ')
#         c += 1
#     print ()
#     r += 1  
    


# n = 3 
# r = 1 
# while (r <= 5):
#     c = 1 
#     while ( c<= r ):
#         print (n, end = ' ')
#         n += 3
#         c += 1
#     print ()
#     r += 1  

# n = 30 
# r = 1 
# while (r <= 5):
#     c = 1 
#     while ( c<= r ):
#         print (n, end = ' ')
#         n -= 2
#         c += 1
#     print ()
#     r += 1  



# city = ["Pune", "Mumbai", "Nagpur", "Nashik", "Aurangabad"]
# city.append("Solapur")
# print(city)



# city = ["Pune", "Mumbai", "Nagpur", "Nashik", "Aurangabad"]
# city.pop(2)
# print(city)


# list1 = [1,34,65,85,96,47]
# print ("original list is ", list1)
# list1.insert(2,11)
# print (list1)



# def wish():
#     print ("Good Morning")  
# wish()

# def wish(name):
#     print("Good Morning",name)
# wish("Tushar")

# def wish():
#     r = int(input("Enter redius  "))
#     a = 3.14*r*r
#     print (a)
# wish()



def simpleintrest():
    p = float(input("Enter principle amount "))
    n = float(input("Enter no of year "))
    r = float(input("Enter rate of intrest "))
    s = (p*n*r)/100
    print("total amount = ", p)
    print("Simple intrest is = ", s )
simpleintrest()