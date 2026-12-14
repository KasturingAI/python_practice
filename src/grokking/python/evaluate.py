def apply_operation(func):
    #print(f'Outer Function Operation setup for {func.__name__}')
    def operate(n1, n2):
        print(f'Applying Operation {func.__name__}')
        result = func(n1, n2)
        print(f'Result Computed for {func.__name__} and result is {result}')
        return result
    return operate

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n2-n1


addition_op = apply_operation(add)
sub_op = apply_operation(subtract)

print(f'Original Name of Function `add` is {add.__name__}')
print(f'Wrapper Name of Function `add` is {addition_op.__name__}')
print(f'Original Name of Function `subtract` is {subtract.__name__}')
print(f'Wrapper Name of Function `subtract` is {sub_op.__name__}')

