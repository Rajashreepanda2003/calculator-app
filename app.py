from calc_func import do_addition,do_subtraction,do_division
from multiply import do_multiplication

def main():
    print("Welcome to the Calculator App")

"""
    select the function from given option
    1.add
    2.subtract
    3.multiply
    4.divide
    """
def main():
    input_choice=input("please enter your choice(1, 2,3,4):")
    
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if input_choice == '1':
        result= do_addition(a,b)
    elif input_choice == '2':
        result= do_subtraction(a,b)
    elif input_choice == '3':
        result= do_multiplication(a,b)
    elif input_choice =='4':
        result= do_division(a,b)
    else:
        print("Invalid choice")
        return
    print(f"the result is: {result}")
if __name__ =="__main__":
    main()

        

    