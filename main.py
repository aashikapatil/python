bot_name: str = 'Bot'
print(f'Hello I\'m {bot_name}! How can I help you today')

while True:
    user_input: str = input('You: ').lower()

    if user_input in ['hi', 'hello']:
        print(f'{bot_name}: Hello there! How can I assist you today?')
    elif user_input in ['bye', 'goodbye']:
        print(f'{bot_name}: Goodbye! Have a great day!')
    elif user_input in ['+', 'add', 'addition']:
        print(f'{bot_name}: Okay lets do some addition! Please enter two numbers:')
        try:
            num1: float = float(input('first number: '))
            num2: float = float(input('second number: '))
            print(f'{bot_name}: the sum is {num1 + num2}')
        except ValueError:
            print(f'{bot_name}: Oops! That doesnt seem like a valid number')
    elif user_input in ['-', 'subtract', 'subtraction']:
        print(f'{bot_name}: Okay lets do some subtraction! Please enter two numbers:')
        try:
            num3: float = float(input('first number: '))
            num4: float = float(input('second number: '))
            print(f'{bot_name}: the total is {num3 - num4}')
        except ValueError:
            print(f'{bot_name}: Oops! That doesnt seem like a valid number')
    elif user_input in ['*', 'multiply', 'multiplication']:
        print(f'{bot_name}: Okay lets do some multiplcation! Please enter two numbers:')
        try:
            num5: float = float(input('first number: '))
            num6: float = float(input('second number: '))
            print(f'{bot_name}: the product is {num5 * num6}')
        except ValueError:
            print(f'{bot_name}: Oops! That doesnt seem like a valid number')
    elif user_input in ['/', 'divide', 'division']:
        print(f'{bot_name}: Okay lets do some division! Please enter two numbers:')
        try:
            num7: float = float(input('first number: '))
            num8: float = float(input('second number: '))
            print(f'{bot_name}: the total is {num7 / num8}')
        except ValueError:
            print(f'{bot_name}: Oops! That doesnt seem like a valid number')
    else:
        print(f'{bot_name}: Sorry, I dont know that command')