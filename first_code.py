x = int(input())
y = int(input())
z = int(input())
n = int(input())

coordinates = [
    [i, j, k]
    for i in range(x+1)
    for j in range(y + 1)
    for k in range(z+1)
    if i+j+k != n
]

print(coordinates)

# n = int(input())
# for num in range (1,n+1):
#     print(num, end="");

# def is_leap(year):
#     leap = False
    
#     if year%400==0 :
#         leap = True
#     elif year%100==0 : 
#         leap = False
#     elif year%4==0 :
#         leap = True
#     else :
#         leap = False
    
#     return leap

# year = int(input())
# print(is_leap(year))

# n = int(input())
# if n%400==0 : print("True")
# elif n%100==0 : print("False")
# elif n%4==0 : print("True")
# else : print("False")

# n = int(input())
# for num in range(0,n):
#     print(num*num)

# n = int(input("enter n: "))
# for num in range (0,n):
#     print(n*n)

# for num in range(1,11):
#     if num == 7:
#         continue
#     print(num)

# for num in range(1,11):
#     if num ==5:
#         break
#     print(num)

# a = int(input("enter a: "))
# b = int(input("enter b: "))
# print(a//b)
# print(a/b)

# language = "python"
# for letter in language:
#     print(letter)

# for i in range(12,17):
#     print(f"no. is {i}")

# nums = [1,2,3]
# for ber in nums:
#     print("process:", ber)
#     print("done:", ber)
# print("all done")

# models = ["fable", "gemini", "claude"]
# for model in models:
#     print(model)

# n1 = int(input("n1: "))
# n2 = int(input("n2: "))
# n3 = int(input("n3: "))
# if (n1>=n2) and (n1>=n3) : largest = n1
# elif (n2>=n1) and (n2>=n3) : largest = n2
# else : largest = n3
# print('largest no. is: ', largest)

# age = (int(input("enter age: ")))
# print ("Adult") if age>=18 else print ("minor")

# a = int(input("enter a: "))
# if(a<18): 
#     if(a<0): print("invalid")
#     else : print ("okay")
# else : print("a>18")

# age = (int(input("Enter age: ")))
# if (age<0) : print("no")
# elif(age<=18) : print("maybe")
# else : print("yes")

# firstname_db = "pari"
# lastname_db = "bainsla"

# firstname = input("enter firstname: ")
# lastname = input("enter lastname: ")

# if(firstname == firstname_db) and (lastname == lastname_db) : print("lovely")

# else : print("retry")

# a = int(input("enter age: "))
# if(a<=18) : print("not eligible for driving")

# else : print("eligible")

# a = int(input("Enter a: "))
# b = int(input("Enter b: "))

# print(a+b)
# print(a-b)
# print(a*b)

# print("Hello Pari")
# print no
# print(90)
# print("90")
# print('90')

# declaring varaible
# name = "Paru";
# print(name)

# '''comment'''


#Sum of two numbers
# number1 = 10;
# number2 = 67;
# sum = number1 + number2;
# print(sum);


# changing values
# name = "xyz"
# print(name)
# name = "abc"
# print(name)


# a=1; b="uio";
# print(a);
# print(b);

# a,b=1, "pari";
# print(a,b);
# print(b,a);

# a=b="pari";
# print(a,b);

# print("Hello, World!")

# string = "pari";
# print (string)

# string = "cool";
# print (string)

# a, b, c = 5, 3.2, "Hello";
# print(a)
# print(b)
# print(c)
# print(a, b, c)

# site_name = xite_name = "Pari"
# print (site_name, xite_name);

# int = 2;
# float = 2.7;
# num = int + float;
# # print(num);
# print (type(num));

# int = "3";
# str = "12";
# num = int + str;
# print (num);
# print (type(num));

# num = 3;
# str = "7";

# str = int(str);
# print(str);
# sum = num + str;
# print(sum);


# int = 4;
# float = 2.5;
# num = int + float;
# print(num);
# print(type(num));

# inti = 6;
# strr = '7';
# strr = int(strr);

# num = inti + strr;
# print(num);

# print("Pari is beautiful", end= ' ') ;
# print("She is Powerful");

# print("Pari", 24, "Dashing", sep=" 💕 ")

# num = 10;
# name = "paru";
# print(7);
# print("bainsla");
# print(num);
# print(name);

# print('it is raining' + ' since morning');

# x=5;
# y=10;
# print('The value of x is {} and y is {}'.format(x,y));
# print('{},{}'.format(x,y));
# print('{},{}'.format(y,x))

# num = input('Enter a number: ');    the input() function always reads user input as text
# num = int(input("Enter the number: "))
# print("You entered: ", num);
# print("type of data: ", type(num));

# print(5+6);
# print(7//2);
# print(7%2);
# print(2**3);

# num1=3;
# num2=8;
# print(num1-num2)


# r=8;
# r%=r;
# print(r);

# t=10;
# t//=r;
# print(t);


# a=9;
# b=7;
# print(a<=b);
# print(a!=b)


# a=6
# b=9
# print((a>2) and (b<2));

# a=7;
# b=9;
# c="pari";
# d='bainsla';
# e='pari';

# print(c is not e);
# print (a is b);

# a = 'pari';
# b = {1,2,3}
# print( 'p' in a);
# print (1 in b);

# x = int(input("Enter x: "));
# y = int(input("Enter y: "));
# result = (x<y)
# print(result)
# print(f"x<y => {result}");

# x = int(input("Enter x: "));
# y = int(input("Enter y: "));
# result = (x != y);
# print(f"x != y --> {result}")

# age = int(input("Enter the age: "));
# citizen = input("Indian Citizen (yes/no): ");

# result = (age>=18) and (citizen == "yes");
# print (result);

# passcode = "1345"
# entered_code = input("Enter passcode: ");

# result = (passcode == entered_code);
# print(f"Is passcode == entered code? {result}");

# result = (passcode != entered_code)
# print(f"Is passcode not equal to entered code? {result}")

# print(bool(0))
# print(bool(90))
# print(bool("pari"))
# print(bool("false"))
# print(bool(""))

# n = int(input("enter: "))
# if (n%2 != 0):
#     print ("Weird");
# elif(n%2==0 and 2<=n<=5):
#     print("Not Weird");
# elif(n%2==0 and 6<=n<=20):
#     print("Weird")
# else: print("Not Weird")

# age = int(input("Enter your age: "))
# if (age>=18):
#     print("Allowed!");
# else : print("Restricted");