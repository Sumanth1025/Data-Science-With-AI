# def evennumb(num):
#     for i in range(2,num+1,2):
#         yield i
# go=evennumb(10)
# print(next(go))
# print(next(go))
# print(next(go))
# print(next(go))
# print(next(go))
# print(next(go))




# import random
# def otpgen():
#     while True:
#         otp=random.randint(100000,999999)
#         yield otp
# otpgen1=otpgen()
# print(next(otpgen1))
# print(next(otpgen1))
# print(next(otpgen1))
# print(next(otpgen1))
# print(next(otpgen1))
# print(next(otpgen1))
# print(next(otpgen1))
# print(next(otpgen1))
# print(next(otpgen1))
# print(next(otpgen1))




# def fibbonicseries():
#     a,b=0,1
#     while True:
#         yield a
#         a,b=b,a+b
# fibbonicseries1=fibbonicseries()
# print(next(fibbonicseries1))
# print(next(fibbonicseries1))
# print(next(fibbonicseries1))
# print(next(fibbonicseries1))
# print(next(fibbonicseries1))
# print(next(fibbonicseries1))
# print(next(fibbonicseries1))
# print(next(fibbonicseries1))





                                        #Decorators
# def guestintake(func):
#     def wrapper():
#         print('Initialize Guest stay')
#         func()
#         print('Hope you have a nice stay')
#     return wrapper
# @guestintake
# def greet():
#     print('welcome guest')
# greet()


def decor1(func):
    def wrapper():
        print("Decorator 1 - Start")
        func()
        print("Decorator 1 - End")
    return wrapper
def decor2(func):
    def wrapper():
        print("Decorator 2 - Start")
        func()
        print("Decorator 2 - End")
    return wrapper
@decor1
@decor2
def display():
    print("Hello World")
display()