#exception handling - allows a program to gracefully handle unexpected events (like invalid input or missing files) without crashing.
#there are different types of exception handling - eg ValueError, NameError, ZeroDivisionError

try:
    num = int(input("enter a number : "))
    print(num)

except ValueError:
    print("Plz enter a valid integer: ",ValueError)


print("I am outside try block")



try:
    num1 = int(input("enter a number: "))
    num2 = int(input("enter a anumber: "))
    result = num1/num2
    # result = mun1 + num2
    print("result is : ",result)
    print("result is : ",result1)

except ZeroDivisionError:
    print("division by zero is not allowed")
except ValueError:
    print("please enter numerical value")
except NameError as ex:
    print("the exception is ", ex)

finally:
    print("i will execute no matter what happens")