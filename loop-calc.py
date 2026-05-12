operands = ['+', '-', '*', '/']

while True:
    operand = input('select a operand: ')
    if operand not in operands:
        print('invalid operand! please select a valid operand.')
    else:
        break

while True:
    num1 = float(input('enter a number: '))
    num2 = float(input('enter another number: '))
    if operand == '+':
        print('the result is: ' + str(num1 + num2))
    elif operand == '-':
        print('the result is: ' + str(num1 - num2))
    elif operand == '*':
        print('the result is: ' + str(num1 * num2))
    elif operand == '/':
        if num2 == 0:
            print('error: division by zero is not allowed!')
        else:
            print('the result is: ' + str(num1 / num2))
    elif operand == '%':
        print('the result is: ' + str(num1 % num2))
    elif operand == '**':
        print('the result is: ' + str(num1 ** num2))
    elif operand == '//':
        print('the result is: ' + str(num1 // num2))
    elif operand == 'sqrt':
        print('the result is: ' + str(num1 ** 0.5))
    elif operand == 'log':
        import math
        try:
            print('the result is: ' + str(math.log(num1, num2)))
        except ValueError:
            print('error: invalid input! please enter valid numbers.')
    confirm = input('do you want to continue? (y/n): ')
    if confirm != 'y':
        print('goodbye!')
        break
    else:
        print('starting over...')
