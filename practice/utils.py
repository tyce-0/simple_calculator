'''utility function for the calculator package.'''


def is_valid_number(value):
    '''check if the import value is a valid number.'''

    try:
        float(value)
        return True
    except ValueError:
        return False
    
def is_even(number):
    '''check if the input number is even.'''
    return number %2 == 0