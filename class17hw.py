try:
    age=int(input('Please enter your age: '))\
    
    if age <0:
        print('Your age cannot be negative')
    elif age >120:
        print('Please enter a realistic age')
    else:
        print('Your age is', age)
    
    if age <18:
        print('You are a minor')
    else:
        print('You are an adult')


except ValueError:
    print('Error: Please Enter A Valid Number')