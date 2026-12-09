### Strings in Python

| Operation            | Description                                                                                                       | Example                                                                                                    | Immutability |
|----------------------|-------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|--------------|
| Create a String      | In Python a string can be created using single quote or double quote                                              | ```python val1="name", val2='name' ```                                                                     | YES          |
| Concatenation        | Two or more Strings can be concatenated using `join()` or using `+` operator                                      | ```python full_name = last_name + first_name ```                                                           | YES          |
| Indexing             | In python string is considered as an array of characters, so indexing can be done for them                        | ```python str_value = "Python" first_char = str_value[0], last_char = str_value[-1] # negative indexing``` | YES          |
| Length               | In python the length of the string can be calculated using `len()`                                                | ```python str_val = "Python" print(len(str_val)) #6```                                                     | YES          |
| Slicing              | As we know the python string literals is considered as an array of characters, slicing can be done using indexing | ```python str_val="Python" print(str_val[0:2]) #Py print(str_val[2:]) #thon```                             | YES          |
| Removing Whitespaces | Using `strip()` it can remove whitespaces, linebreaks etc from the start and end of the string literals           | ```python str_val = "   \nPython   \n" print(str_val.strip()) #Python```                                   | YES          |
| Case Conversion      | Using `upper()` and `lower()` the string literal can be converted to the specific case type                       | ```python val = "Python" print(val.upper()) #PYTHON print(val.lower()) # python```                         | YES          |
| Replace              | Using `replace(old, new)` in python we can replace the occurence of the string literal with new literal           | ```python val = "Python, Java, C++" print(val.repalce("Java","Ruby")) #Python, Ruby, C++```                | YES          |
| Split                | Unlike Slicing, it will break the string based on the delimiter provided into a list                              | ```python val = "Python, Java, C++" print(val.split(",")) #["Python","Java","C++"]```                      | YES          |

### Controlling Loops
There is a distinctive feature in python which uses `else` as the execution completion of `for` and `while` loop.
- For/While loop's else part will be executed ONLY when the loop has completed its execution normally, i.e., there is no break statement executed in the loop.

```python
def execution_for_else(arr):
    for elem in arr:
        if elem == 1:
            print('For Loop Continued')
            continue
        if elem == 2:
            print('For Loop Break')
            break
    else:
        print(arr)


def execution_while_else(arr):
    ind = 0
    while ind < len(arr):
        if arr[ind] == 1:
            print('While Loop Continued')
            ind += 1
            continue
        if arr[ind] == 2:
            print('While Loop Break')
            break
        ind += 1
    else:
        print(arr)

if __name__ == '__main__':
    """"
    Below Functions Produce Output 
        For Loop Continued
        For Loop Break
        While Loop Continued
        While Loop Break
    """
    execution_for_else([1,2,5,6,7,8]) 
    execution_while_else([1,2,5,6,7,8])
    
    """"
    Below Function produce Output as 
    
        For Loop Continued
        [1, 5, 6, 7, 8] # Else part got executed as `break` was not encountered during loop execution and loop has completed success execution
        While Loop Continued
        [1, 5, 6, 7, 8] # Else part got executed as `break` was not encountered during loop execution and loop has completed success execution
        
    """""
    execution_for_else([1,2,5,6,7,8])
    execution_while_else([1,2,5,6,7,8])
```

### Collections in Python – List
**List** → List is a group of related or unrelated data types enclosed under `[]` brackets. 
```python
same_data_type = [101,102,103,104]
mix_data_type = ['python',3.11,2,'version']
empty_list = []
```
#### List Features
- List is zero-based index, and we can access the data using index of the list `same_data_type[0] #101`. Python also supports negative indexing where the element's index in negative starts from the end of the list `same_data_type[-1] #104`, `same_data_type[-2] #103` and so on.
- List also supports slicing using `[]` brackets `list[start:stop:step]` -> `same_data_type[0:4:2] #101,103` and so on.

| Method                | Description                                                                                                                                                                                                                                                                          | Example                                                                                                                                                      | 
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `append()`            | This method of list is used to append the elements (list or single value) as a new entry in the list, if it is single value then it is added as the next available index of the list and if element itself is list then it will be added as nested list at the next available index. | ```python list_1 = [1,2,3,4] list_2 = [5,6] list_1.append(list_2) #[1,2,3,4,[5,6]]```                                                                        |
| `extend()`            | This method of list is used to extend the list with the elements of the another list or single value and adds the elements of the new list as a single index value in the existing list                                                                                              | ```python list_1 = [1,2,3,4] list_2 = [5,6] list_1.extend(list_2) #[1,2,3,4,5,6]```                                                                          |
| `remove(element)`     | This method of list is used to remove the element of the list by its value                                                                                                                                                                                                           | ```python list_1 = ['Bob','John','Merry'] list_1.remove('Bob') list_1=['John','Merry']``` (If the value is not found in the list it will throw `ValueError`) |
| `pop(index)`          | It removes the value from the specific index of the list and return that value so that program can use the popped element                                                                                                                                                            | ```python list_1 = ['Bob','John','Merry'] list_1.pop(0) -> 'Bob'```                                                                                          | 
| `clear()`             | It will clear all the entries from the list and make empty list                                                                                                                                                                                                                      | ```python list_1=[1,2,3,4] list_1.clear() -> list_1= [] ```                                                                                                  |
| `sort(reverse=False)` | It sorts the elements of the list based on the alphabetical order                                                                                                                                                                                                                    | ```python list_1=[3,2,1,5,4,6] list_1.sort() -> list_1=[1,2,3,4,5,6], list_1.sort(reverse=True) -> list_1=[6,5,4,3,2,1]```                                   |
| `reverse()`           | It reverses the list without sorting                                                                                                                                                                                                                                                 | ```python list_1=[3,2,1,5,6] list_1.reverse() -> list_1=[6,5,1,2,3]```                                                                                       |
| `index(value)`        | It returns the index of the first occurrence of the value from the list, raises `ValueError` if the value is not present in the list                                                                                                                                                 | ```python  list_1 = [1,2,1,3,4] list_1.index(1) -> 0```                                                                                                      |
| `count(value)`        | It count the total occurence of the value in the list, if the value is not present in the list it will return 0                                                                                                                                                                      | ```python list_1= [1,2,1,3,4] list_1.count(1) -> 2, list_1.count(0) -> 0```                                                                                  |


### Collections in Python – Tuples
Tuples in Python are the fixed size sequence defined in python as `()`, once initialized can't be modified, therefore, this is immutable, however, if the elements is the tuples are modifyiable or mutabl then it can be modified but the reference of the element never changes in tuple.
```python
red_color = (256,0,0)
numbers = (50,)

## Accessing tuple elements
var = red_color[0]  #256
```

### Collections in Python - Dictionary
Dictionary is a key-value pair similar to a map, it is initialized using `{}` in python. It majorly contains key and value in the form of `{key:value}` pair.

| Method     | Description                                                           | Example                                                                                                                                                                                                         |
|------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `keys()`   | Returns all the keys of the dictionary in python                      | ```python dict_1 = {"user_name":"Rohit","password":1234,"email":"rohit@email.com"} for key in dict_1.keys(): print(key) -> "user_name","password","email"```                                                    |
| `values()` | Return all the values of the keys in the dictionary                   | ```python dict_1 = {"user_name":"Rohit","password":1234,"email":"rohit@email.com"} for value in dict_1.values(): print(key) -> "Rohit","1234","rohit@email.com"```                                              |
| `items()`  | Return pair (key, value) which allow the access of both key and value | ```python dict_1 = {"user_name":"Rohit","password":1234,"email":"rohit@email.com"} for key,value in dict_1.items(): print(key) -> "user_name" and "Rohit","pasword" and "1234","email" and "rohit@email.com"``` |

### Collections in Python – Set and Membership 
Set is an unordered list of the elements that contains only unique elements in the collections. A set is created using `{}` braces with the elements defined within the braces. Or, alternatively, it can be created using set() by passing the list of elements.
```python
s1 = {} # This by default creates as dictionary
s2 = {1,2,4,3,2,1} # {1,2,3,4} # This will create a set
s3 = set([1,2,1,1]) # {1,2}
```
**Membership testing** → In a set we can't access the elements by index, rather use `in` to check the membership of the element in the set.
```python
s2 = {1,2,4,3,2,1}
def check_membership():
    if 1 in s2:
        return True
    return False
```

| Method               | Description                                                                                    | Example                                                     |
|----------------------|------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| Union ( \| )         | Combine elements of both the sets                                                              | ```python s1 = {1,2,3} s2={2,3,4} -> s1 \|s2 = {1,2,3,4}``` |
| Intersection (&)     | Keep only items found in both the sets                                                         | ```python s1 = {1,2,3} s2={2,3,4} -> s1 &s2 = {2,3}```      |
| Difference (-)       | Keep the items that in first set but not in the second                                         | ```python s1 = {1,2,3} s2={2,3,4} -> s1-s2 = {1}```         |
| Symmetric Difference | Keep the items that are found in either sets but not in both                                   | ```python s1 = {1,2,3} s2={2,3,4} -> s1^s2 = {1,4}```       |
| `add()`              | Add element in the given set.                                                                  | ```python s1 = {1,2,3} s1.add(4) -> s1 = {1,2,3,4}```       |
| `remove(item)`       | Remove the item from the set, however if the item is not present in the set returns `keyError` | ```python s1 = {1,2,3} s1.remove(3) -> s1 = {1,2}```        |
| `discard(item)`      | Remove the item from the set, however if the item is not present it does nothing.              | ```python s1 = {1,2,3} s1.remove(3) -> s1 = {1,2}```        |

### Collections in Python – Choosing the right one

```mermaid
flowchart TD
    A['START'] --> B["Do I need Key Value Pairs?"]
    B --> |YES| C['DICTIONARY']
    B --> |NO| D["Is the order of the item is important?"]
    D --> |YES| E["Do i need to change the data later?"]
    D --> |NO| F["Do i need unique elements or fast look-up?"]
    F --> |YES| G["SET"]
    F --> |NO| H["LIST"]
    E --> |YES| H
    E --> |NO| I["TUPLE"]
```

### Important Questions related to Collections for Interview
**1. What is the output of the following slice operation?**
```python
data = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(data[::-2][1:4])
```
Answer -> 
- This will be a reverse list by 2 steps [9,7,5,3,1]
- One to four will output → [7,5,3]

**2. What is the resulting length of this list?**
```python
items = [1, 2, 3]
items[1:1] = [8, 9]
print(len(items))
```

Answer ->
- items[1:1] will be empty indexing between 1 and 2 index
- Assigning [8,9] will insert it at one index will result in [1,8,9,2,3]

**3. What happens if you try to remove an element that appears twice?**
```python
values = [10, 20, 30, 20]
values.remove(20)
print(values)
```

Answer → Removing the element from the list having more than one occurrence will remove only the first occurrence of the element from the list
- values list after removal – [10,30,20]

**4- What happens during this unpacking operation?**
```python
values = (1, 2, 3)
a, b = values
```

Answer ->
- Unpacking operation should unpack all the tuple elements as a new variable having the same number of variables as in tuple
- Python strictly enforces that the number of variables on the left must match the number of items in the sequence on the right during unpacking (unless using * syntax). Two variables vs. three items cause a `ValueError`: too many values to unpack.

**5 - What is the result of adding two tuples (t3)?**
```python
t1 = (1, 2)
t2 = (3, 4)
t3 = t1 + t2
t4 = (10,20)
t5 = (10,)
t6 = t5 + t4 #(10,10,20)
```

Answer → It created the merged tuple (1,2,3,4). The + operator concatenates tuples, creating a new tuple containing the elements of the first followed by the elements of the second.

**6. What does this code output?**
```python
pairs = [(1, 'one'), (3, 'three'), (2, 'two')]
pairs.sort(key=lambda pair: pair[1])
print(pairs)
```

Answer → sorting is by second tuple's elements, i.e., [(1, 'one'),( 3, 'three'),( 2, 'two')]

**7. What happens if you run this set comprehension on a list of mutable lists?**
data = [[1], [2]]; s = {x for x in data}

Answer → It raises a TypeError because lists are unhashable.
Sets require their elements to be hashable (immutable). Lists are mutable and cannot be stored in sets.

**8. You run the following code. Why is output empty?**
```python
numbers = [1, 2, 3]
m = map(lambda x: x * 2, numbers)
print(list(m)) # Prints [2, 4, 6]
output = list(m)
print(output)
```

Answer → Iterators in Python are “one-pass” (consumable); once traversed, they are exhausted.
map returns an iterator. The first list(m) consumes all items yielded by the iterator. Subsequent attempts to iterate over m yield nothing.

**9. What happens if you try to add an attribute to a built-in integer?**
```python
x = 10
x.new_attr = 5
```

Answer → AttributeError: Built-in types like int do not support adding arbitrary attributes.
Built-in immutable types (int, str, float) typically have a fixed memory layout and do not have a __dict__ to store new attributes.

**10. A common Python “gotcha” involves mutable default arguments. What does this code print?**
```python
def add_item(item, box=[]):
    box.append(item)
    return box

print(add_item("A"))
print(add_item("B"))
```

Answer → ['A'] then ['A', 'B']: The default list is created once at definition time and shared across calls.
The list [] is created once when def executes. Every call that uses the default appends to that same persistent list object.

**11. What is the primary purpose of the if __name__ == "__main__": block?**
Answer → It allows code to be executed when the file is run as a script but prevents that same code from running when the file is imported as a module.
When a file is imported, __name__ is set to the filename. When run directly, __name__ is set to "__main__". This check prevents side effects (like running tests or print statements) from triggering just because you imported a function from the file.

**12. You have two modules: stats.py (containing a function mean) and main.py. In main.py, you write:**
```python
mean = 0
from stats import mean
print(mean([1, 2, 3]))
```

Answer → The variable mean is overwritten by the imported function, and the code prints 2.0.
Python executes the script line by line. Line 1 assigns 0 to mean. Line 2 imports the function mean and binds it to the same name mean in the current namespace, overwriting the integer.

**13. A student names their file math.py to practice math functions. Inside, they try to import math to use math.pi. What happens?**
Answer → It raises an ImportError or AttributeError (Circular Import).
This is “name shadowing.” Since the current directory is first in sys. Path, import math finds the local math.py instead of the standard library. The script attempts to import itself, often leading to initialization errors or missing attributes.

**14. You are processing file paths. Why should you use os.path.join("folder", "file.txt") instead of "folder/" + "file.txt"?**

Answer → os.path.join handles operating system differences, using \ on Windows and / on macOS/Linux correctly.
Hardcoding path separators (like / or \) makes code non-portable. os.path.join uses the correct separator for the OS running the code, ensuring the program runs correctly on Windows, Linux, and macOS.

**15. Analyze the code below. What happens when Client("Acme") is called?**
```python
class Client:
    def __init__(self, name):
        self.name = name
        
        return True

    
```

Answer → A TypeError is raised because __init__ must return None.
__init__ is a constructor hook; returning anything other than None is strictly forbidden and causes a runtime error.





### Variables Scope and Shadowing
In python variable follows LGB rule for shadowing, in case a built-in variable name is used, it will first look for the Local scope, then global scope, and then use built-in variables. For example: -

```python
list=[5,6,7]
def modify_list():
    list = [1,2,3]
    print(list) #Refer to Local Scope
modify_list()
print(list) #Refer to Global Scope
```
**In case the same `list` in global needs to be modified then use `global` keyword**
```python
list=[5,6,7]
def modify_list():
    global list
    list = [1,2,3]
    print(list) #Refer to Global Scope
modify_list()
print(list) #Refer to Global Scope
```

### Python's Function Argument Types
- Positional arguments
- Keyword arguments

In Python, positional arguments are the one that matches the order defined in the function definition at the time of calling the function.
```python
def func_1(name:str,age:int,salary:float):
    return f'{name} with {age} and salary {salary}'

func_1('Rohit',34,300000000.00) #Valid
func_1(34,'Rohit',300000000.00) #In-Valid
```

In Python, keyword arguments are used to pass the argument values with their parameter name so that ordering can be interchanged during function invocation.
```python
def func_1(name:str,age:int,salary:float):
    return f'{name} with {age} and salary {salary}'

func_1('Rohit',34,300000000.00) #Valid
func_1(age=34,name='Rohit',salary=30000000.00) #Valid
```
**There is a strict rule in python if positional and keyword arguments are getting used together, then all the positional arguments should be before the keyword argument
```python
def func_1(name:str,age:int,salary:float):
    return f'{name} with {age} and salary {salary}'

func_1('Rohit',salary=300000000.00,age=34) #Valid
#func_1(age=34,salary=30000000.00,'Rohit') #In-Valid
```

### Mutable default Problem
**Problem: Python evaluates default argument values only once, when the function is defined, not every time the function is called.**

If you use a mutable object (like a list [] or dictionary {}) as a default value, Python creates that object exactly once. Every single time you call the function without providing that argument, Python recycles the same list. If Call A adds an item to the list, that item stays there.
When Call B runs, it sees the item added from Call A.
This creates "phantom" data that leaks from one function call to the next, causing bugs that are tough to track down.

Fix is not to use the default as mutable instance rather use `None` and create a fresh list if invocation doesn't pass any value.
```python
def default_mutable(names=[]):
    print(names)
```

```python
def default_mutable(names=None):
    if names is None:
        names = []
    print(names)
```

### Closure and Inner Functions
Closure can be defined as functions as Object in python, in python if we define a function using `def` keyword then it is actually an Object behind the scenes. It is used when a generic function is defined with generic implementation for different types of functions as argument. Also, in Closures the parent function implementation is independent of the calling function. Means, the same closure function can be re-used to different calling functions.

```python
def compute_sq_area(length):
    return length * length

def compute_rect_area(length, breadth):
    return length * breadth

def compute_circle_area(radius):
    return 3.14*(radius*radius)

def surface_area(func, shape):
    return f'Area of the {shape} is {func}'

def generic_comments(func, shape):
    return f'Logging {shape} is {func}'


sq = compute_sq_area(10)
rect = compute_rect_area(10,20)
cir = compute_cicle_area(2)

print(surface_area(sq,'square'))
print(surface_area(rect,'rectangle'))
print(surface_area(cir,'circle'))
print(generic_comments(sq,'square'))
```

Inner Function can be defined as the function defined within the Outer or parent function, It is mostly getting used when there is a fixed requirement of one parameter, i.e., parent function, and it needs to be re-used with different types of other parameters for child or nested function. Inner function is the tightly bound with the parent function where the parent function implementation is fixed and on top of that inner function is getting executed.
```python
def outer_counter(factor):
    count = 0
    def multiplier(number):
        nonlocal count
        count += 1
        print(f'Current count is {count}')
        return count + (number * factor)
    return multiplier

p1 = outer_counter(10)
print(f'Multiplier Value is {p1(2)}')
print(f'Multiplier Value is {p1(3)}')
print(f'Multiplier Value is {p1(2)}')
# O/P
#Current count is 1
#Multiplier Value is 21
#Current count is 2
#Multiplier Value is 32
#Current count is 3
#Multiplier Value is 23
```

### Lambda Functions in Python
Lambda is an anonymous function in python that runs in-memory, and it's a throwaway function that is rarely getting used or used for a single statement like filter etc.
```text
syntax = lambda <argument_1>,<argument_2> : <argument_1> * <argument_2> or any operation
```
```python
def sq_number(num):
    return num*num

# Equivalent to the above, defined function
value = lambda x:x*x
```
### Comprehension and Function tooling
**List Comprehension** → List comprehension is the approach of iterating over the list collections in python without using traditional `for` loop. It is faster than traditional `for` loop and `def` function definition as it elimnates the requirement of defining the function and executing the methods of a list like `append()` which is executed in python, however, a comprehension list is getting executed at C-level.
```python
# Traditional for loop
nums = [1,2,3,4,5]
def square():
    squares = []
    for num in nums:
        squares.append(num ** 2)

# List Comprehension        
squares = [num ** 2 for num in nums]
## Square of Only even numbers
square_even = [num ** 2 for num in nums if num %2==0]
```
**Nested and Conditional List Comprehension** → Extended version of List Comprehension where the iteration is over a list of list elements using comprehension expression and operation is applied on top of the element.
```python
nums = [[1,2,3],[4,5,6],[7,8,9]]
def squares():
    res = []
    for num in nums:
        for n in num:
            res.append(n**2)

res = [n**2 for num in nums for n in num]
combination_1 = [1,2,3,4,5]
combination_2 = [0]
combine = [(val1, val2) for val2 in combination_2 for val1 in combination_1]
```
**Zip List Comprehension** → Unlike nested comprehension where the loop runs in nested form, `zip()` is pythonic function that runs the for loop in parallel where it takes one element from the first list and second element from the second list.
```python
list_1 = [1,2,3,4,5]
list_2 = [2,3,4,5,6]
merged = [(e1,e2) for e1,e2 in zip(list_1,list_2)]
print(merged)
## If the List is not of same size, then zip will run only till the length of the smaller list
list_1 = [1,2,3,4,5]
list_2 = [2,3,4]
merged = [(e1,e2) for e1,e2 in zip(list_1,list_2)]
print(merged)
```
**Dictionary and Set Comprehension** → Like List Comprehension we can create set or dictionary comprehension, and it is equally performannt as it will be running at C-level speed skipping the needs to pythonic function like `add()` creating the key value etc.
```python
list_1 = [1,2,2,3,4,5,5]
set = {elem for elem in list_1}

keys = ["apple","banana","orange","mango"]
values = [2,3,5,6]
dict_1 = {key:value for key,value in zip(keys,values)}
```
**Function Tools**
We have three types of function tools: -
1. `map(func, iterable)` -> This is a function tooling that helps in applying the function `func` passed as method argument to all the elements in the list and transform it into a map object that returns a lazy-iterator, which can be used by `next()` to access each element at a time. This is performant when the dataset or list is too large and consumes a lot of memory if loaded at once like list-comprehension.
```python
list_1 = [1,2,3,4,5,6]
itr = map(lambda x:x**2, list_1)
print(next(itr))
print(next(itr))
print(next(itr))
print(list(itr))
```

2. `filter(func, iterable)` -> This is a function tooling that helps in filtering the elements from the list based on criteria pased as `func` and return the iterator object whcih can be used with `next()` or `list()` to get the values of the filtered list.
```python
list_1 = [1,2,3,4,5,6]
itr = filter(lambda x : x % 2 == 0,list_1)
print(next(itr))
print(next(itr))
print(list(itr))
```

3. `functools.reduce(func, iterable, initializer)` -> This is a method that reduces the values of the list to the applied operation using `func` into a single value. Note-> `initializer` is used to start the accumulator. It works where the first two elements will be used to accumulate the value and then the third element onwards will be keep on operating to the accumulator and finally the accumulator will be returned as a result.
```python
from functools import reduce

list_1 = [1,2,3,4,5,6]
def running_sum(x,y):
    print(f'Accumulator {x} and current value = {y}')
    return x + y

res = reduce(running_sum, list_1)
#O/P: -
#Accumulator 1 and current value = 2
#Accumulator 3 and current value = 3
#Accumulator 6 and current value = 4
#Accumulator 10 and current value = 5
#Accumulator 15 and current value = 6
#Total Sum - 21

res = reduce(running_sum, list_1,10)
#O/P:
#Accumulator 10 and current value = 1
#Accumulator 11 and current value = 2
#Accumulator 13 and current value = 3
#Accumulator 16 and current value = 4
#Accumulator 20 and current value = 5
#Accumulator 25 and current value = 6
#Total Sum - 31


list_1 = [1,2,3,4,5,6]
reduced_sum = reduce(lambda x,y:x+y, list_1)
print(reduced_sum)
```
### Objects in Python
In python everything is an object, be it method, class, variable, operators etc. 

`dir()` -> It is used to give all the attribute, methods on the calling object.
`type()` -> It is used to give the details regarding what type of object.
`help()` -> It gives the implementation details of the python object.

**Class and Instance variable trap**
```python
class Shipment:

    alert = 'RED'
    def __init__(self,name):
        self.name = name

if __name__ == '__main__':
    s1= Shipment('Avenger')
    s2 = Shipment('Ranger')
    
    # Modifying class variable `alert` using instance rather than ClassName
    s1.alert = 'GREEN' # This will create a new instance variable under s1 instance.
    print(s1.alert) # This will use instance variable created above
    print(s2.alert) # This still uses Class Variable

    ## Correct way to modify the class variable is 
    Shipment.alert = 'GREEN'
    print(s1.alert) # This still uses Class Variable
    print(s2.alert) # This still uses Class Variable
```

### Inheritance, Overriding, and Overloading 
Inheritance can be defined as extending and re-suing the behavior of one class into another class. 
```python
class Vehicle:

    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type

    def drive(self):
        return 'This is vehicle Drive'

class Car(Vehicle):

    def __init__(self,model):
        super().__init__('CAR')
        self.model = model

    def four_tyres(self):
        return 'Car has four tyres'

class Truck(Vehicle):
    def __init__(self, model):
        super().__init__('TRUCK')
        self.model = model


    def drive(self):
        return 'Heavy Vehicle Drive'

    def eight_tyres(self):
        return 'Truck has eight tyres'

if __name__ == '__main__':
    v = Vehicle('Earth Moving')
    c = Car('SEDAN')
    t = Truck('GOODS')

    print(v.vehicle_type)
    print(v.drive())
    print('=======================')

    print(c.vehicle_type)
    print(c.model)
    print(c.drive())
    print(c.four_tyres())
    print('=======================')
    print(t.vehicle_type)
    print(t.model)
    print(t.drive())
    print(t.eight_tyres())
```

**Polymorphism** → Using polymorphism single method in an interface allows performing different implementations in different classes extending or using that interface.
Below is the example where we have a parent class called Vector, and it can be inherited by Vector2D, Vector3D, and so on to extend the behavior of this class and can be implemented in their own way. For example → Vector2D uses two variables to compute magnitude, and Vector3D uses three variables instead this is called **Method Overloading**. This can be defined as when the child clas provides its own implementation where the method is already defined in the parent class. 

```python
import math
class Vector:

    def __init__(self):
        pass

    def calculate_magnitude(self):
        pass

class Vector2D(Vector):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y

    def calculate_magnitude(self):
        return math.sqrt(self.x*self.x + self.y * self.y)

class Vector3D(Vector):
    def __init__(self, x, y, z):
        super().__init__()
        self.x = x
        self.y = y
        self.z = z

    def calculate_magnitude(self):
        return math.sqrt(self.x*self.x + self.y * self.y + self.z * self.z)
```
**Dunder Methods and Operator Overloading** 
Similar to the custom parent class and child class methods getting overloaded, we can also overload the Dunder Methods and Operators that are defined as a part of the Python data model.
```python
import functools


class Vector:
    def __init__(self,components=None):
        self.components = components

    def __len__(self):
        print('This is custom Vector Len')
        return len(self.components)

    def __add__(self, other):
        print('This is custom Add method')
        if not isinstance(other,Vector):
            return 0
        return [x+y for x,y in zip(self.components, other.components)]

    def __getitem__(self, item):
        print('This is custom get item')
        return self.components[item]


if __name__ == '__main__':
    v1 = Vector([1,2,3,4,5])
    v2 = Vector([6,5,4,3,1])
    print(len(v1))
    print(v1 + v2)
    print(v1[1])

# O/P: - 
#This is custom Vector Len
#5
#This is custom Add method
#[7, 7, 7, 7, 6]
#This is custom get item
#2
```
**Multiple Inheritance**
If class C inherits from A and B (class C(A, B):), and both A and B have a method named start(), which one does Python call by default when C().start() is invoked? → The MRO follows the order defined in the class header.
```python
class A:
    def __init__(self):
        print('This is A\'s init method...')

    def start(self):
        print('This is A start')

class B:
    def start(self):
        print('This is B start')

class C(A,B):
    pass

if __name__ == '__main__':
    c = C() ## This uses MRO (Method resolution Order)
    c.start()
    


# O/P:
# This is A's init method...
# This is A start
```

### Error handling and debugging
There are two main categories of Python error:
1. Syntax error → This occurs when the interpreter can't parse the Python code due to the language's syntx rule. This is commonly known as a Compilation error.
2. Runtime error → An exception occurs when the code is syntactically valid, but the error occurs during the execution of the code. There are three main categories of runtime errors: 
   1. `TypeError` -> It occurs when the operation is applied on the incompatible data types. ```python sum = "Hello" + 20 ``` (Adding __add__ on the numeric and string datatypes are incompatible, therefore, it raises a `TypeError`)
   2. `ValueError` -> It occurs when the function receives the argument correctly, but the type of the value that has been passed as argument is of invalid data-type. ```python value = int("abc")``` (int function receives corect amount of argument, but the value itself is invalid i.e., String and expected is Integer)
   3. `IndexError` -> It occurs while accessing the elements of the collections that is outside the valid range. ```python elems = [1,2,3,4] ele=elems[10]```.

 
```python
class AuthError(Exception):
   pass
def compute_and_transact(*, user, password, amount, account_to):
    
    try:
        ## Auth Logic 
        auth = (user == 'User')
        password = (password == 'password')
    except AuthError:
        raise AuthError('Error due to Authentication')
    else: # SUCCESS SCENARIO and TRY is Dedicated for auth check onl
        # Validate the Account and transact
        pass
    finally:
        pass
```
### Unit Testing with `unittest`
```python
from unittest import TestCase

def division(a,b):
    if b <= 0:
        raise ValueError('Denominator can\' be negative')
    return a//b

class TestDivision(TestCase):

    def test_division(self):
        division(1,2)

    def test_division_exception(self):
        with self.assertRaises(ValueError) as err:
            division(3,0)
        assert err.exception.args[0] == 'Denominator can\' be negative'

```
### Unit Testing with `pytest`
`pytest` is a library that auto-detects the test function using `test_` function definition. 
```python
import pytest

def divide(a, b):
    if b <= 0:
        raise ArithmeticError('Divide by 0 is not support')
    return a//b

@pytest.fixture
def setup():
    return {'id':1,'name':'Rohit'}

def test_id(setup):
    assert setup['id'] == 1

def test_divide():
    divide_res = divide(4,2)
    assert divide_res == 2

def test_failure():
     with pytest.raises(ArithmeticError) as err:
        divide(3,0)
        assert err.value == ArithmeticError('Divide by 0 is not support')
```

### Files and Context Manager in Python
In Python, we use `open()` function to read/write/append(update) the file content using context manager which provides a file handle to perform the operation over the file.
**Reading a text file**
```python
def read_file():
    with open(file='logging.txt',mode='r',encoding='utf-8') as file_handle:
        for lines in file_handle.read():
            print(lines,end='')


if __name__ == '__main__':
    read_file()
```
**Reading a CSV Content**
```python
from csv import DictReader


def read_csv():
    with open(file='employee.csv',mode='r',encoding='utf-8') as file_handle:
        csv_reader = DictReader(file_handle)
        for row in csv_reader:
            employee_tuple = (row['Employee Name'],row['Employee Id'],row['Department'])
            print(employee_tuple)
        

if __name__ == '__main__':
    read_csv()
```
**Write to a file or override the file content
```python
from csv import DictWriter


def write_log():
    with open(file='logging.txt',mode='w',encoding='utf-8') as file_handle:
        for i in range(0,10):
            file_handle.write(f'[ERROR]: This is error content {i}\n')
        print('Written Successfully')

def write_to_csv():
    with open(file='employee.csv',mode='w',encoding='utf-8') as csv_handle:
        writer = DictWriter(csv_handle,fieldnames=['Employee ID','Employee Name','Department'])
        writer.writeheader()
        names = ['Rohit Raj','John','Bob','Rahul','Preeti','Mohan','Nikhil','Kunal','Rajat','Rajesh']
        for i in range(0, 10):
            writer.writerow({'Employee ID':(i+10000),'Employee Name':names[i],'Department':'Engineering'})
    print('Written Successfully to CSV')


if __name__ == '__main__':
    #write_log()
    write_to_csv()
```

**`w` mode overrides the file content which is not practical always in real-world scenario**, therefore we have `a` (append) mode, that will append to the given file.
```python
from csv import DictWriter


def append_to_csv():
    with open(file='employee.csv',mode='a',encoding='utf-8') as csv_handle:
        appender = DictWriter(csv_handle,fieldnames=['Employee Age','Employee Name','Department'])
        appender.writeheader()
        names = ['a','b','c','d','e','f','g','h','i','j','k','l']
        for i in range(10,20):
            appender.writerow({'Employee Age':i+100000,'Employee Name':names[i-10],'Department':'TECH'})

        print('Appended Successfully')

append_to_csv()
```
**Working with binary files and large files for processing**
- Reading and Writing Bytes → Reading a binary file is different from reading from a text file, it contains bytes, and representation is unlike loading the content of the file and applying encoding as UTF-8 similar to text data, where Python file handler loads the file from the disk and automatically applies encoding to convert them into text while reading text data from the disk.
- Seek and Tell → Tell are used to return the current position of the file cursor, and seek is used to move the file cursor to the specific position in the file
- Chunking → It is challenging to load the entire file into python's memory in case the file is large, therefore python provides `chunk_size` for reading the file content incrementally and process them.

```python
def read_image_bytes():
    chunk = 4096
    with open(file='Python-logo.png',mode='r+b') as image_handler:
        reader = image_handler.read(chunk)
        print(image_handler.tell())
        print(image_handler.seek(5,0))


read_image_bytes()
```

**JSON and Serialization**
`json.dumps(payload)` -> Convert JSON into String representations from a python object.
`json.dump(obj, file)` -> Write a python object directly to a file
`json.loads(json_str)` -> Convert JSON string to a python object.
`json.load(file)` -> Convert file data into Python Object

```python
import json
import pickle

complex_content = {
   'id':12345,
   'employee':{
      'department': ["IT","ENGINEERING","ENGINEERING",'CORPORATE'],
      'age_salary':(34,1000000),
      'branches':['Bangalore','NA','Americas']
   }
}

def json_write():
   with open('json_file.json',mode='w') as file_json_handler:
      ## This is serialization when the List/Tuple will be converted as List in JSON (It will lose the tuple as List)
      json.dump(complex_content,file_json_handler)

   print('JSON Written Successfully')

def pickle_write():
   with open(file='pickle_file.pkl',mode='wb') as pkl_write_handler:
      pickle.dump(complex_content, pkl_write_handler)
   print('Pickle File Written Successfully')

def json_read():
   with open(file='json_file.json',mode='r') as read_handler:
      print(f'JSON Content after deserialization {json.load(read_handler)}')

def pickle_read():
   with open(file='pickle_file.pkl',mode='rb') as read_handler:
      print(f'Pickle Content after deserialization {pickle.load(read_handler)}')



json_write()
pickle_write()
json_read()
pickle_read()


# O/P: 
# JSON Written Successfully
# Pickle File Written Successfully
# JSON Content after deserialization {'id': 12345, 'employee': {'department': ['IT', 'ENGINEERING', 'ENGINEERING', 'CORPORATE'], 'age_salary': [34, 1000000], 'branches': ['Bangalore', 'NA', 'Americas']}}
# Pickle Content after deserialization {'id': 12345, 'employee': {'department': ['IT', 'ENGINEERING', 'ENGINEERING', 'CORPORATE'], 'age_salary': (34, 1000000), 'branches': ['Bangalore', 'NA', 'Americas']}}
```

**Direct Writing / Reading to the Files**
```python
import json
from pathlib import Path


def read_from_file():
    read_file = Path('inventory.json')
    content = read_file.read_text('utf-8')
    file_content = json.loads(content)
    for key in file_content:
        print(key)


read_from_file()
```
**Different File modes**

| Mode | Usage                         | If File is missing?             | Existing Contents                                | Special Features                                                  |
|------|-------------------------------|---------------------------------|--------------------------------------------------|-------------------------------------------------------------------|
| "r"  | Read Text                     | Raises `FileNotFound` exception | Preserved                                        | Default mode and file cursor starts with beginning                |
| "w"  | Write Text                    | Creates file                    | Erased Immeidately                               | Suitable for replacing entire file                                |
| "a"  | Append Text                   | Creates file                    | Preserved                                        | All write goes to end and file cursor always lies at the end      |
| "x"  | Create a new file and write   | Create file                     | Opening fails if file exists                     | Raises `FileExistsException` to avoid overridding of the file     | 
| "r+" | Read and Write text           | Raises `FileNotFound` error     | Preserved initially and override during write    | Cursor Start at beginning and write override at cursor position   | 
| "w+" | Write and read text           | Create File                     | Erased Immediately                               | After write file cursor has to moved to beginning using `seek(0)` |
| "a+" | Append and read text          | Create file                     | Preserved                                        | Cursor initially at end and write appended after seeking          |
| "x+" | Create a file and read, write | Opening fails if file exists    | Exclusive creation for both reading and writting |

Note – **If b is appended, then it will be the same operation with binary file data** ("rb+", "wb+","a+b" or "ab+", etc.)

### Iterators and Generators
**Iterables** → These are the data containers that contain a group of data, but there is no mechanism to track the position of the data itself. 
**Iterators** → These are the objects that act as the cursor and maintain the current position of the element being retrieved from the iterables.

**Manual Iteration with `iter()` and `next()`**
