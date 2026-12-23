from calculator import Calculator
from datetime import datetime
class AdvancedCalculator:
    def __init__(self):
        self.calc=Calculator()
        self.history=[]
        self.load_history()
    def save_history(self,expression):
        current_time=datetime.now().strftime("%d-%m_%Y %H:%M:%S")
        history_entry=f"{current_time}|{expression}"
        self.history.append(history_entry)
        with open("history.txt","a") as file:
            file.write(history_entry+"\n")
    def load_history(self):
        try:
            with open("history.txt","r") as file:
                self.history=file.read().splitlines()
        except FileNotFoundError:
            self.history=[]
    def show_history(self):
        if not self.history:
            print("No calculation history")
        else:
            print("\n calculation history: ")
            for item in self.history:
                print(item)
    def clear_history(self):
        self.history.clear()
        with open("student.txt","w") as file:
            file.write("")
        print("history cleared")
    
    def run(self):
        while True:
            print("\n================ADVANCED CALCULATOR==================")
            print("1.ADDITION")
            print("2.SUBTRACTION")
            print("3.MULTIPLICATION")
            print("4.DIVISION")
            print("5.MODULUS")
            print("6.POWER")
            print("7.SQUARE ROOT")
            print("8.FACTORIAL")
            print("9.PERCENTAGE")
            print("10.VIEW HISTORY")
            print("11.CLEAR HISTORY")
            print("16.natural logarithm")
            print("12.EXIT")
            print("13. Sine")
            print("14. Cosine")
            print("15. tangent")
            print("16.natural algarithm")
            print("17.algarithm with base 10")
            print("18.algarithm with base 2")
            try:
                choice=int(input("enter your choice "))
                if choice==12:
                    print("calculator closed!")
                    break
                if choice==10:
                    self.show_history()
                    continue
                if choice==11:
                    self.clear_history()
                    continue
                if choice not in range(1,23):
                    print("invalid choice")
                    continue
                if choice==7 or choice==8:
                    a=float(input("enter a number: "))
                    if choice==7:
                        result=self.calc.squre_root(a)
                        expression=f"square root of {a} ={result}"
                    else:
                        result=self.calc.factorial(a)
                        expression=f"factorial of {a}=result"
                if choice in [13,14,15]:
                    angle=float(input("enter angle in degrees:"))
                    if choice==13:
                        result=self.calc.sine(angle)
                        expression=f"sin({angle})= {result}"
                    elif choice==14:
                        result=self.calc.cosine(angle)
                        expression=f"cos({angle})={result}"
                    elif choice==15:
                        result=self.calc.tangent(angle)
                        expression=f"tan({angle})={result}"
                elif choice in [16,17,18,19,20,21,22]:
                    number=float(input("enter a positive number: "))
                    if choice==16:
                        result=self.calc.logarithm(number)
                        expression=f"log({number})={result}"
                    elif choice==17:
                        result=self.calc.logarithm10(number)
                        expression=f"log10({number}={resutl})"
                    elif choice==18:
                        result=self.calc.logarithm2(number)
                        expression=f"log2({number}={result})"
                else:
                    a=float(input("enter first number: "))
                    b=float(input("enter the second number: "))
                    if choice==1:
                        result=self.calc.addition(a,b)
                        symbol="+"
                    elif choice==2:
                        result=self.calc.subtraction(a,b)
     
                        symbol="-"
                    elif choice==3:
                        result=self.calc.multiplication(a,b)
                        symbol="x"
                    elif choice==4:
                        result=self.calc.division(a,b)
                        symbol="/"
                    elif choice==5:
                        result=self.calc.modulus(a,b)
                        symbol="%"
                    elif choice==6:
                        result=self.calc.power(a,b)
                        symbol="^"
                    elif choice==9:
                        result=self.calc.percentage(a,b)
                        symbol=" % of "
                        symbol="^"
                    expression=f"{a} {symbol} {b} = {result}"
                print("Result: ",result)
                self.save_history(expression)
            except ValueError as e:
                print("Invalid input: ",e)
            except ZeroDivisionError as e:
                print("Math error! ",e)

            except OverflowError:
                print("number is too large")
if __name__=="__main__":
    app=AdvancedCalculator()
    app.run()



       