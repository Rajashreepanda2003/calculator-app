from calc_func import do_addition,do_subtraction
from multiply import do_multiplication
from area import area_of_rectangle



"""
    select the function from given option
    1.add
    2.subtract
    3.multiply
    4.calculate area of rectangle

"""
def main():
    print("Welcome to the calculator app")
    input_choice=input("please enter your choice(1,2,3,4):")
    
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if input_choice == '1':
        result= do_addition(a,b)
    elif input_choice == '2':
        result= do_subtraction(a,b)
    elif input_choice == '3':
        result= do_multiplication(a,b)
    elif input_choice == '4':
        length=a
        width=b
        result=area_of_rectangle(length,width)
    else:
        print("Invalid choice")
        return
    print(f"the result is: {result}")
if __name__ =="__main__":
    main()

        

    