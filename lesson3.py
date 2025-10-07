
# gpa = int(input())
# gender=input()


# if gpa > 3 and gender == "male":
#     if gender == "male":
#     print("ok")
# else: 
#     print("not ok")

# a = int(input())

# if a >= 2 and a <= 17:
#     b = 3
#     p = a * a + b * b
# else:
#     b = 5
# p = (a + b) * (a + b)
     
# print(p)
# while True: 
#     num= int(input("give me a num\n"))
#     print(num**2)
 
 
# ogabek=input()
# for i in range(10):
#     print(f"{ogabek} is awesome!" )
# text1=input()
# number = int(input())
# for i in range(number):
#     print(f"{text1}")

# name=input()
# for i in range(0,10):
#     print(i,name)
# n=int(input())
# for i in range(n+1):
#     print(f"The square of the number {i} is {i * i}")
# n=int(input())
# for i in range(n):
#     print(n*19)


# for i in range(1,11):
#     print(f"{2} x {i}={2*i}")

# for num in range(1,11):
#     for i in range(1,11):print(f"{num} x {i}={num*i}")
#     print()


score=0
life=3
print("welcome to quiz world 🎯".title())
print("tepy".capitalize())
   
print("let's get started".capitalize())

print("multiplication game".title())
print("")

print("question1")

print("what is 2x2")

print("a.4")
print("b.5")
print("c.10")

answer= input("your answer:")
if answer=="a":
    score+=100
    print("correct")
else:
    print("incorrect")
    life -=1

print("you have",life, "life(s) left.")
print("your score is:", score) 



print("question2")

print("what is 5x300")

print("a.25")
print("b.150")
print("c.1500")

answer= input("your answer:")

if answer=="c":
    score+=100
    print("correct")
else:
    print("incorrect")
    life -=1

print("you have",life, "life(s) left.")
print("your score is:", score) 


print("question3")

print("what is 5x2500")

print("a.13500")
print("b.12500")
print("c.1500")

answer= input("your answer:")

if answer=="b":
    score+=100
    print("correct")
else:
    print("incorrect")
    life -=1

print("you have",life, "life(s) left.")
print("your score is:", score) 


print("question4")

print("what is 10x34500")

print("a.345000")
print("b.3450000")
print("c.1500")

answer= input("your answer:")

if answer=="a":
    score+=100
    print("correct")
else:
    print("incorrect")
    life -=1

print("you have",life, "life(s) left.")
print("your score is:", score) 

print("question5")

print("what is 67000x0")

print("a.0")
print("b.3450000")
print("c.1500")

answer= input("your answer:")

if answer=="a":
    score+=100
    print("correct")
else:
    print("incorrect")
    life -=1

print("you have",life, "life(s) left.")
print("your score is:", score) 

print("question6")

print("what is 10x540000")

print("a.5400000")
print("b.3450000")
print("c.1500000")

answer= input("your answer:")

if answer=="a":
    score+=100
    print("correct")
else:
    print("incorrect")
    life -=1

print("you have",life, "life(s) left.")
print("your score is:", score) 

print("question7")

print("what is 60x10000")

print("a.6000000")
print("b.60000")
print("c.600000")

answer= input("your answer:")

if answer=="b":
    score+=100
    print("correct")
else:
    print("incorrect")
    life -=1

print("you have",life, "life(s) left.")
print("your score is:", score) 


print(f"🎯 Final Score: {score})")
print(f"❤️ Lives left: {life}")
if score >= 100 and life > 0:
   print("🎊 CONGRATULATIONS!🎊")
else:
    print("💀 Oof! You lost...")
    




















   





    
