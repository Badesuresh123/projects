import math
class Calculator:
    def addition(self,a,b):
        return a+b
    def subtraction(self,a,b):
        return a-b
    def multiplication(self,a,b):
        return a*b
    def division(self,a,b):
        if b==0:
            raise ZeroDivisionError("doest not divisible by zero")
        return a/b
    def modulus(self,a,b):
        if b==0:
            raise ZeroDivisionError("Zero not taken")
        return a%b
    def factorial(self,a):
        if a<0 or not a.is_integer():
            raise ValueError("enter positive numbers")
    def power(self,a,b):
        return a**b
    def sqrt(self,a):
        if a<0:
            ValueError("enter positive numbers")
        return sqrt(a)
    def percentage(self,a,b):
        return (a/100)*b
    def sine(self,angle):
        radians=math.radians(angle)
        return math.sin(radians)
    def cosine(self,angle):
        radians=math.radians(angle)
        return math.cos(radians)
    def tangent(self,angle):
        radians=math.radians(angle)
        return math.tan(radians)
        if math.isclose(math.cos(radians),0,abs_tol=1e-12):
            raise ValueError("Tangent is undefined at this angle")
        return math.tan(radians)
    def logarithm(self,number):
        if number<=0:
            raise ValueError("Number must be greater than zero")
        return math.log(number)
    def logarithm10(self,number):
        if number<=0:
            raise ValueError(("number must be greater than zero"))
        return math.log10(number)
        
    def logarithm2(self,number):
        if number<=0:
            raise ValueError("number must be greater than zero")
        return math.log2(number)
    
