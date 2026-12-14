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
Iterating through `for` loop or using comprehension iteration loads entire elements of the iterables in-memory which consumes and block the python's runtime memory, so if accessing all the elements is not required we can go with the lazy loading of the elements from the iterables therefore we can use `iter()` to get the iterator and call `next()` to retrieve the elements one by one from the iterables. However, we need a mechanism to stop the iteration once the end of the iterables reached, to handle that scenario we have `StopIteration` error or singnal that marks the end of the iteration, and thus we can gracefully handle and stop calling `next()` over the iterator handle. Iterators are generally used to handle the large files where loading the entire file at once in-memory can crash the application, therefore, we use iterators and generators to iterate through all lines or chunks of the file and process them incrementally.
```python
def manual_iteration():
    list_1 = [1,2,3,4,6,7,8]
    iterator_handle = iter(list_1)
    try:
        while True:
            print(next(iterator_handle),end=' ')
    except StopIteration :
        print('',end='\n')
        print('End of the items in the List')

if __name__ == '__main__':
    manual_iteration()

# O/P:
#1 2 3 4 6 7 8
#End of the items in the List
```
**Creating Custom iterator using `yield`**
```python
def counter(value):
    print('Start Generating the Counter')
    initial_value = 0
    while initial_value < value:
        yield initial_value
        initial_value+=1
    print('Finished Execution')

if __name__ == '__main__':
    itr = counter(3)
    while True:
        try:
            print(f'Counter is at {next(itr)}')
        except StopIteration:
            break

# O/P:
# Start Generating the Counter
# Counter is at 0
# Counter is at 1
# Counter is at 2
# Finished Execution
```
**Comprehension Generator Expression**
Similar to list comprehension we can create generator expression using `()` instead of `[]` that is used for list comprehension.
```python
def list_comphrehension():
   list_1 = [1,2,3,4,5,6]
   return [x*x for x in list_1]

def generator_comprehension():
   list_1 = [1,2,3,4,5,6]
   return (x*x for x in list_1)


if __name__ == '__main__':
   print(f'Loading entire list in-memory {list_comphrehension()}')
   gen_itr = generator_comprehension()
   print('===============================================================')
   print(f'Created a Generator Function {gen_itr}')
   while True:
      try:
         print(f'Iterating through {next(gen_itr)}')
      except StopIteration:
         print('Processing completed one-by-one')
         break

#O/P:
#Loading entire list in-memory [1, 4, 9, 16, 25, 36]
#===============================================================
#Created a Generator Function <generator object generator_comprehension.<locals>.<genexpr> at 0x10dc5c110>
#Iterating through 1
#Iterating through 4
#Iterating through 9
#Iterating through 16
#Iterating through 25
#Iterating through 36
#Processing completed one-by-one
```
**Chaining Generators for a real-world scenario**
In practice or in any enterprise application, it is always required to process the iterables in chained form. For example – Suppose we have a raw text which is significantly large, to apply operations like `split()`, `trim()`, converting to numbers and squaring them using a list could be spiked on the runtime memory of the python, therfore we can use generators where will be split and perform all the operations one by one loading the text in memory.
```python
import sys

raw_text = "  10,  20,  bad_data, 30,  45,  60,  bad_data, 75,  90,  100,  15,  bad_data,  25,  35, 50,  65,  80,  bad_data, 95,  110,  120,  135,  bad_data, 150,  165,  180,  195,  bad_data, 210,  225,  240,  bad_data,  255,  270, 285,  300,  315,  bad_data, 330,  345,  360,  375,  bad_data, 390,  405,  420,  435,  bad_data, 450,  465,  480,  bad_data,  495,  510, 525,  540,  555,  bad_data, 570,  585,  600,  615,  bad_data, 630,  645,  660,  675,  bad_data, 690,  705,  720,  bad_data,  735,  750, 765,  780,  795,  bad_data, 810,  825,  840,  855,  bad_data, 870,  885,  900,  915,  bad_data, 930,  945,  960,  bad_data,  975,  990, 1005,  1020,  1035,  bad_data, 1050,  1065,  1080,  1095,  bad_data, 1110,  1125,  1140,  1155,  bad_data, 1170,  1185,  1200,  bad_data,  1215,  1230, 1245,  1260,  1275,  bad_data, 1290,  1305,  1320,  1335,  bad_data, 1350,  1365,  1380,  1395,  bad_data, 1410,  1425,  1440,  bad_data,  1455,  1470, 1485,  1500,  1515,  bad_data, 1530,  1545,  1560,  1575,  bad_data, 1590,  1605,  1620,  1635,  bad_data, 1650,  1665,  1680,  bad_data,  1695,  1710, 1725,  1740,  1755,  bad_data, 1770,  1785,  1800,  1815,  bad_data, 1830,  1845,  1860,  1875,  bad_data, 1890,  1905,  1920,  bad_data,  1935,  1950, 1965,  1980,  1995,  bad_data, 2010,  2025,  2040,  2055,  bad_data, 2070,  2085,  2100,  2115,  bad_data, 2130,  2145,  2160,  bad_data,  2175,  2190, 2205,  2220,  2235,  bad_data, 2250,  2265,  2280,  2295,  bad_data, 2310,  2325,  2340,  2355,  bad_data, 2370,  2385,  2400,  bad_data,  2415,  2430, 2445,  2460,  2475,  bad_data, 2490,  2505,  2520,  2535,  bad_data, 2550,  2565,  2580,  2595,  bad_data, 2610,  2625,  2640,  bad_data,  2655,  2670, 2685,  2700,  2715,  bad_data, 2730,  2745,  2760,  2775,  bad_data, 2790,  2805,  2820,  2835,  bad_data, 2850,  2865,  2880,  bad_data,  2895,  2910, 2925,  2940,  2955,  bad_data, 2970,  2985,  3000,  3015,  bad_data, 3030,  3045,  3060,  3075,  bad_data, 3090,  3105,  3120,  bad_data,  3135,  3150, 3165,  3180,  3195,  bad_data, 3210,  3225,  3240,  3255,  bad_data, 3270,  3285,  3300,  3315,  bad_data, 3330,  3345,  3360,  bad_data,  3375,  3390, 3405,  3420,  3435,  bad_data, 3450,  3465,  3480,  3495,  bad_data, 3510,  3525,  3540,  3555,  bad_data, 3570,  3585,  3600,  bad_data,  3615,  3630, 3645,  3660,  3675,  bad_data, 3690,  3705,  3720,  3735,  bad_data, 3750,  3765,  3780,  3795,  bad_data, 3810,  3825,  3840,  bad_data,  3855,  3870, 3885,  3900,  3915,  bad_data, 3930,  3945,  3960,  3975,  bad_data, 3990,  4005,  4020,  4035,  bad_data, 4050,  4065,  4080,  bad_data,  4095,  4110, 4125,  4140,  4155,  bad_data, 4170,  4185,  4200,  4215,  bad_data, 4230,  4245,  4260,  4275,  bad_data, 4290,  4305,  4320,  bad_data,  4335,  4350, 4365,  4380,  4395,  bad_data, 4410,  4425,  4440,  4455,  bad_data, 4470,  4485,  4500,  4515,  bad_data, 4530,  4545,  4560,  bad_data,  4575,  4590, 4605,  4620,  4635,  bad_data, 4650,  4665,  4680,  4695,  bad_data, 4710,  4725,  4740,  4755,  bad_data, 4770,  4785,  4800,  bad_data,  4815,  4830, 4845,  4860,  4875,  bad_data, 4890,  4905,  4920,  4935,  bad_data, 4950,  4965,  4980,  4995,  bad_data, 5010,  5025,  5040,  bad_data,  5055,  5070, 5085,  5100  "
def chaining_list():
   parsed_list = raw_text.split(',')
   formatted_list = [x.strip() for x in parsed_list]
   number_list = [x for x in formatted_list if x.isnumeric()]
   sq_list = [int(x)*int(x) for x in number_list]
   return sq_list

def chaining_generators():
   parsed_list = raw_text.split(',')
   formatted_gen = (x.strip() for x in parsed_list)
   num_gen = (x for x in formatted_gen if x.isnumeric())
   sq_list = (int(x) * int(x) for x in num_gen)
   return sq_list

if __name__ == '__main__':
   res_from_list = chaining_list()
   res_from_gen = chaining_generators()
   print(f'#Size of List {sys.getsizeof(res_from_list)}')
   print(f'#Size of Generator {sys.getsizeof(res_from_gen)}')
   print(f'#Result from List {res_from_list}')
   print(f'#Result from Generator ',end='')
   while True:
      try:
         print(next(res_from_gen),end=' ')
      except StopIteration:
         break


# O/P:
#Size of List 2872
#Size of Generator 224
#Result from List [100, 400, 900, 2025, 3600, 5625, 8100, 10000, 225, 625, 1225, 2500, 4225, 6400, 9025, 12100, 14400, 18225, 22500, 27225, 32400, 38025, 44100, 50625, 57600, 65025, 72900, 81225, 90000, 99225, 108900, 119025, 129600, 140625, 152100, 164025, 176400, 189225, 202500, 216225, 230400, 245025, 260100, 275625, 291600, 308025, 324900, 342225, 360000, 378225, 396900, 416025, 435600, 455625, 476100, 497025, 518400, 540225, 562500, 585225, 608400, 632025, 656100, 680625, 705600, 731025, 756900, 783225, 810000, 837225, 864900, 893025, 921600, 950625, 980100, 1010025, 1040400, 1071225, 1102500, 1134225, 1166400, 1199025, 1232100, 1265625, 1299600, 1334025, 1368900, 1404225, 1440000, 1476225, 1512900, 1550025, 1587600, 1625625, 1664100, 1703025, 1742400, 1782225, 1822500, 1863225, 1904400, 1946025, 1988100, 2030625, 2073600, 2117025, 2160900, 2205225, 2250000, 2295225, 2340900, 2387025, 2433600, 2480625, 2528100, 2576025, 2624400, 2673225, 2722500, 2772225, 2822400, 2873025, 2924100, 2975625, 3027600, 3080025, 3132900, 3186225, 3240000, 3294225, 3348900, 3404025, 3459600, 3515625, 3572100, 3629025, 3686400, 3744225, 3802500, 3861225, 3920400, 3980025, 4040100, 4100625, 4161600, 4223025, 4284900, 4347225, 4410000, 4473225, 4536900, 4601025, 4665600, 4730625, 4796100, 4862025, 4928400, 4995225, 5062500, 5130225, 5198400, 5267025, 5336100, 5405625, 5475600, 5546025, 5616900, 5688225, 5760000, 5832225, 5904900, 5978025, 6051600, 6125625, 6200100, 6275025, 6350400, 6426225, 6502500, 6579225, 6656400, 6734025, 6812100, 6890625, 6969600, 7049025, 7128900, 7209225, 7290000, 7371225, 7452900, 7535025, 7617600, 7700625, 7784100, 7868025, 7952400, 8037225, 8122500, 8208225, 8294400, 8381025, 8468100, 8555625, 8643600, 8732025, 8820900, 8910225, 9000000, 9090225, 9180900, 9272025, 9363600, 9455625, 9548100, 9641025, 9734400, 9828225, 9922500, 10017225, 10112400, 10208025, 10304100, 10400625, 10497600, 10595025, 10692900, 10791225, 10890000, 10989225, 11088900, 11189025, 11289600, 11390625, 11492100, 11594025, 11696400, 11799225, 11902500, 12006225, 12110400, 12215025, 12320100, 12425625, 12531600, 12638025, 12744900, 12852225, 12960000, 13068225, 13176900, 13286025, 13395600, 13505625, 13616100, 13727025, 13838400, 13950225, 14062500, 14175225, 14288400, 14402025, 14516100, 14630625, 14745600, 14861025, 14976900, 15093225, 15210000, 15327225, 15444900, 15563025, 15681600, 15800625, 15920100, 16040025, 16160400, 16281225, 16402500, 16524225, 16646400, 16769025, 16892100, 17015625, 17139600, 17264025, 17388900, 17514225, 17640000, 17766225, 17892900, 18020025, 18147600, 18275625, 18404100, 18533025, 18662400, 18792225, 18922500, 19053225, 19184400, 19316025, 19448100, 19580625, 19713600, 19847025, 19980900, 20115225, 20250000, 20385225, 20520900, 20657025, 20793600, 20930625, 21068100, 21206025, 21344400, 21483225, 21622500, 21762225, 21902400, 22043025, 22184100, 22325625, 22467600, 22610025, 22752900, 22896225, 23040000, 23184225, 23328900, 23474025, 23619600, 23765625, 23912100, 24059025, 24206400, 24354225, 24502500, 24651225, 24800400, 24950025, 25100100, 25250625, 25401600, 25553025, 25704900, 25857225, 26010000]
#Result from Generator 100 400 900 2025 3600 5625 8100 10000 225 625 1225 2500 4225 6400 9025 12100 14400 18225 22500 27225 32400 38025 44100 50625 57600 65025 72900 81225 90000 99225 108900 119025 129600 140625 152100 164025 176400 189225 202500 216225 230400 245025 260100 275625 291600 308025 324900 342225 360000 378225 396900 416025 435600 455625 476100 497025 518400 540225 562500 585225 608400 632025 656100 680625 705600 731025 756900 783225 810000 837225 864900 893025 921600 950625 980100 1010025 1040400 1071225 1102500 1134225 1166400 1199025 1232100 1265625 1299600 1334025 1368900 1404225 1440000 1476225 1512900 1550025 1587600 1625625 1664100 1703025 1742400 1782225 1822500 1863225 1904400 1946025 1988100 2030625 2073600 2117025 2160900 2205225 2250000 2295225 2340900 2387025 2433600 2480625 2528100 2576025 2624400 2673225 2722500 2772225 2822400 2873025 2924100 2975625 3027600 3080025 3132900 3186225 3240000 3294225 3348900 3404025 3459600 3515625 3572100 3629025 3686400 3744225 3802500 3861225 3920400 3980025 4040100 4100625 4161600 4223025 4284900 4347225 4410000 4473225 4536900 4601025 4665600 4730625 4796100 4862025 4928400 4995225 5062500 5130225 5198400 5267025 5336100 5405625 5475600 5546025 5616900 5688225 5760000 5832225 5904900 5978025 6051600 6125625 6200100 6275025 6350400 6426225 6502500 6579225 6656400 6734025 6812100 6890625 6969600 7049025 7128900 7209225 7290000 7371225 7452900 7535025 7617600 7700625 7784100 7868025 7952400 8037225 8122500 8208225 8294400 8381025 8468100 8555625 8643600 8732025 8820900 8910225 9000000 9090225 9180900 9272025 9363600 9455625 9548100 9641025 9734400 9828225 9922500 10017225 10112400 10208025 10304100 10400625 10497600 10595025 10692900 10791225 10890000 10989225 11088900 11189025 11289600 11390625 11492100 11594025 11696400 11799225 11902500 12006225 12110400 12215025 12320100 12425625 12531600 12638025 12744900 12852225 12960000 13068225 13176900 13286025 13395600 13505625 13616100 13727025 13838400 13950225 14062500 14175225 14288400 14402025 14516100 14630625 14745600 14861025 14976900 15093225 15210000 15327225 15444900 15563025 15681600 15800625 15920100 16040025 16160400 16281225 16402500 16524225 16646400 16769025 16892100 17015625 17139600 17264025 17388900 17514225 17640000 17766225 17892900 18020025 18147600 18275625 18404100 18533025 18662400 18792225 18922500 19053225 19184400 19316025 19448100 19580625 19713600 19847025 19980900 20115225 20250000 20385225 20520900 20657025 20793600 20930625 21068100 21206025 21344400 21483225 21622500 21762225 21902400 22043025 22184100 22325625 22467600 22610025 22752900 22896225 23040000 23184225 23328900 23474025 23619600 23765625 23912100 24059025 24206400 24354225 24502500 24651225 24800400 24950025 25100100 25250625 25401600 25553025 25704900 25857225 26010000
```
**Building Custom Iterators** is invaluable in a real-world scenario. For example → Creating an iterator to get the data ranges starting from start to end date incrementally, creating the list of dates will be causing a huge memory spike and can't be useful to have all at once rather it would be more useful if created incrementally when needed one.
We have two dunder methods that can be used to create an iterator, i.e., `__iter__(self)` and `__next__(self)`
```python
import datetime
from datetime import timedelta


class DateRange:

   def __init__(self, start, end):
      self.current = start
      self.end = end

   def __iter__(self):
      return self

   def __next__(self):
      if self.current >= self.end:
         raise StopIteration
      current = datetime.datetime.strptime(self.current,'%Y-%m-%d')
      self.current = datetime.datetime.strftime(current + timedelta(days=1),'%Y-%m-%d')
      return current

if __name__ == '__main__':
   date_range_itr = DateRange('2026-12-01','2026-12-09')
   print(f'#Range Iterator {date_range_itr}')
   try:
      while True:
         print(f'#Date is {next(date_range_itr)}')
   except StopIteration:
      print('#Completed')

# O/P
#Range Iterator <__main__.DateRange object at 0x10be21bd0>
#Date is 2026-12-01 00:00:00
#Date is 2026-12-02 00:00:00
#Date is 2026-12-03 00:00:00
#Date is 2026-12-04 00:00:00
#Date is 2026-12-05 00:00:00
#Date is 2026-12-06 00:00:00
#Date is 2026-12-07 00:00:00
#Date is 2026-12-08 00:00:00
#Completed
```

**Important Questions**
**1. Review the following code:**
```python
data = [1, 2, 3]
it = iter(data)
print(next(it))
print(next(data))
```
Answer → Prints 1 then raises TypeError. `next(it)` works because it is an iterator created by iter(data). `next(data)` fails because the list object is not an iterator.
**2. Review the following code:**
```python
def counter():
    x = 0
    while True:
        x += 1
        yield x

c = counter()
val1 = next(c)
val2 = next(c)
```
Answer → x holds value 2 and persists in memory. The generator paused after incrementing to 2 and yielding it. The variable x stays alive as long as c exists.

**3. We want to yield values from a list item inside a generator. Which syntax is the most concise equivalent to for x in items: yield x?**
Answer → yield from items. `yield` from delegates iteration to the sub-iterator (the list), yielding items one by one.

***4. What is the primary risk of implementing __iter__ but forgetting to implement __next__ in a class intended to be an iterator?**
Answer → TypeError will occur when passing an instance to next() or a for-loop. `iter(obj)` (called by the loop) expects obj to be an iterator, but if __next__ is missing, Python doesn’t treat it as a valid iterator (unless it’s an iterable container returning a separate iterator). If you claimed it’s an iterator by returning self in __iter__, the loop will crash when it tries to call next().

**5. Can a generator expression be subscripted (e.g., gen[0])?**
Answer → No, generators are not subscriptable. You must use next() or a loop to access values.

### Web Communication
Web Communication is a structured network built on client-server architecture, where client entity sends the request through the browser for processing at the server side, and the server processes the client's request and prepares the response and sends back to the client as a result of the request.
```mermaid
sequenceDiagram
    participant A as Client
    participant B as Server
    A ->> B : Client's Request
    B ->> A : Server Response
```
**GET and POST request**
**GET** → This request type is desinged for read-only mode where the client sends the request to the server to retrieve any information without modifying any data on the server end.

| Arguments | Syntax                                                  | Description                                                                                                                                                                                                                           | Response handling                                           |
|-----------|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| URL       | request.get(url)                                        | Method call invoke the GET Api from the server and return the response                                                                                                                                                                | response.status_code, response.json() -> python dictionary  |
| params    | request.get(url, params={'id':1})                       | Method call invoke GET Api from the server with the query parameters and return the response, it creates the request URL nd append the params value as `https://url?id=1`                                                             | response.status_code, response.json() -> python dictionary  |
| headers   | request.get(url, headers={'Accept':"application/json"}) | Method call invoke the GET Api from the server and pass the header arfuments in the url, `https://url?Accept=application/json`                                                                                                        | response.status_code , response.json() -> python dictionary |
| timeout   | request.get(url, timeout=2)                             | `timeout` is used to pass the additional information over the network, so that if the server is unable to respond to the request within the timeout threshold then that request will be stalled and return with HTTP Error code (500) |                                                             |



```python
# GET REQUEST
import requests

def send_get_request():
   url = "https://jsonplaceholder.typicode.com/posts/1"
   response = requests.get(url)
   print(response.status_code)
   print(response.text)

send_get_request()
"""""
O/P: -
200
{
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere repeat provident occaecati excepturi optio reprehenderit",
  "body": "quia et suscipit\nsuscipit recusandae consequuntur expedita et cum\nreprehenderit molestiae ut ut quas totam\nnostrum rerum est autem sunt rem eveniet architect"
}
"""
```

**POST** → This request type is for making updates over the data on the server side and get the updated response post the modification is made on the server side. POST-request typically contains URL, payload as a request body, and header params to pass non-sensitive additional information to the server from the client.

| Arguments | Syntax | Description | Response handling |
|---- | ---- | ----| --- |
|URL | request.post(url) | Send the request to the Server for modifying the data to the server and get the response | response.status_code, response.json() -> Python dictionary |
|json| request.post(url, json={"user_id":1,"age":34}) | Sends request to the server with url and body to retrieve additional parameters from the URL at the server end to perform modification | response.status_code, response.json() -> Returns Python Dictionary |
|timeout | request.get(url, timeout=2) | `timeout` is used to pass the additional information over the network, so that if the server is unable to respond to the request within the timeout threshold then that request will be stalled and return with HTTP Error code (500) | |
```python
import requests

def send_post_request():
    url = 'https://jsonplaceholder.typicode.com/posts'
    new_post = {
        "title": "Learning Python",
        "body": "Requests make API interaction simple.",
        "userId": 1
    }

    response =requests.post(url,json=new_post)
    print(response.status_code)
    print(response.json())
send_post_request()
"""""
O/P:
201
{'title': 'Learning Python', 'body': 'Requests make API interaction simple.', 'userId': 1, 'id': 101}
"""
```
**Network Error and Resilience**
In case of any network failure, if the request is sent to the server over a network and if there is no `timeout` is defined at the request side from client, then the client will be left with waiting indefinitely for the response from the server and will other process post response will be stalled or halted, this is known as Zombie process.To avoid such scenario, client must send the `timeout` keyword argument during request, so that if the response is not received with the timeout threshold then client can get the appropiate response code and take necessary action on it.
As a next step, the client must handle the request and implement retries and exponential back-off so that after certain retiring if the response is still not received, then it can be reported as network failure.
```python
import time

import requests

def fetch_data_with_retries(url, timeout=3, attempts=3):
    initial_attempt = 0
    while initial_attempt < attempts:
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status() # this is the special handling for raising an Exception due to timed-out
            return response.json()
        except (requests.exceptions.ConnectionError, requests.exceptions.ConnectTimeout, requests.exceptions.Timeout, requests.exceptions.HTTPError):
            initial_attempt += 1
            wait_time = 2 ** initial_attempt
            print(f'Waiting for {wait_time} seconds for server to respond attempt {initial_attempt} out of {attempts}')
            time.sleep(wait_time)
    print('All Attempts exhausted')
    return None

fetch_data_with_retries("https://httpbin.org/status/503",3,4)
""""
O/P:
Waiting for 2 seconds for server to respond attempt 1 out of 4
Waiting for 4 seconds for server to respond attempt 2 out of 4
Waiting for 8 seconds for server to respond attempt 3 out of 4
Waiting for 16 seconds for server to respond attempt 4 out of 4
All Attempts exhausted
"""
```
**Important Questions**
**1. Which statement below accurately describes the distinction between GET and POST methods in terms of safety and idempotency, according to HTTP standards?**
Answer → GET is safe and idempotent; POST is neither safe nor idempotent.
GET requests are “safe” (read-only, no server state change) and “idempotent” (multiple identical requests yield the same result). POST is generally considered neither: it modifies the server state (unsafe), and submitting the same POST twice may create duplicate resources (not idempotent).

### SQLLite
```python
import sqlite3

from aiosqlite import cursor

db_connection = sqlite3.connect('inventory_db')

def create_table():
    cursor = db_connection.cursor()
    cursor.execute(
        """
        CREATE TABLE EMPLOYEE(
                                 id INTEGER PRIMARY KEY,
                                 name TEXT,
                                 department TEXT,
                                 salary REAL
        );
        """
    )
    print(f'Table creation successful')
    db_connection.commit()
    db_connection.close()

def insert_records(records):
    cursor = db_connection.cursor()
    cursor.executemany(
        """
        insert into EMPLOYEE (id,name,department,salary) values (?,?,?,?)
        """,
        records
    )
    records = cursor.rowcount
    print(f'{records} inserted Successfully in Employee table')
    db_connection.commit()
    db_connection.close()

def get_records(criteria):
    cursor = db_connection.cursor()
    cursor.execute(
        """
        select id,name,department,salary from EMPLOYEE where id = ?
        """,
        (criteria,)
    )
    res = cursor.fetchall()[0]
    return res
def update(update_value,criteria):
    cursor = db_connection.cursor()
    cursor.execute(
        """
        update EMPLOYEE set salary = ? where id = ? 
        """,
        (update_value,criteria)
    )
    db_connection.commit()
    return cursor.rowcount
#insert_records([(1,'Rohit Raj','Engineering',10000000.00),(2,'Pooja','Engineering',10000000.00)])
#create_table()
#print(get_records(1))
print(f'{update(200000000.00,1)} rows updated successfully')
print(get_records(1))

"""
1 rows updated successfully
(1, 'Rohit Raj', 'Engineering', 200000000.0)
"""
```

### Modules and Packages
**Packages and __init__.py**
Modules in python can be defined as the group of functionality packaged under a single file and group of such modules together lies under same path directory is known as packages, we use `__init__` for marking the normal package as importable python package that can be used in any of the foreign modules or another package.
```shell
motor
|- __init__.py
|- drive_module.py
|- display_module.py
|- engine_module.py
```
Usage of `__init__.py` file:

| Usage | Description | Usage Example |
| --- | ---|----|
|Entry Point | `__init__.py` acts as a entry point of the python's package and it is the first file that gets executed during the python invocation.| ```python #__init__.py MODEL_ID=939383883``` this variable can be used in any of the python module defined under this package. ```python #drive_module.py print(MODEL_ID)```|
|Exposing Clean Interface | `__init__.py` creates a facade, where it exposes the modules with the clear name, so that in case the actual modules name changes in future it just needs to be udpated in the `__init__.py` and no consumers would get impacted due to this change as name of the module alias is not changing. | ```python from drive_module.two_wheeler import two_wheel_drive from engine_module.four_stroke_engine import car_module``` |
|Controlling Export from the Module | Using `__all__ = []` in `__init__.py` developers can control the modules that needs to be exposed, the modules defined under `__all__ = ['two_wheel_drive']`, therefore only "two_wheel_drive" object will be shared by the expternal users | |

**Dot Environment File**
Using `python-dotevn` package we can use `os.environ[]` and `os.getenv(variable, default)`, the file needs to be defined at the root folder `.env` file.
```shell
pip install python-dotenv
src
|-motor
  |- drive_module # Any environ variable defined under `.env` can be accessed in the module.
  |- engine_module # Any environ variable defined under `.env` can be accessed in the module.
|-.env
```


### Concurrency and Parallelism
**Concurrency** is the ability of a program to handle multiple tasks in overlapping intervals using a single CPU core. A Process runs, and it handles the multiple tasks one-by-one so that if one task is computing or waiting, it immediately picks another task for processing after saving the current state of the previous or first task.
**Parallelism** is the ability of a program to run in parallel in two different cores of CPU so that one process handles one task and another process handles another task in parallel. Both the tasks will be executing and waiting or processing in parallel; therefore, the first process never intervenes into another process.
```mermaid
flowchart TD
    A['CPU'] --> |Single Core| B['TASK A']
    B --> |Task A is waiting or computing| C['TASK B']
    C --> |TASK B is waiting or computing| B
    B --> |TASK A is waiting or computing| C
    B --> |TASK A Completed| D['OUTPUT']
    C --> |TASK B Completed| D
```

```mermaid
flowchart TD
    A['CPU'] --> |Core A| B['TASK A']
    A --> |Core B| C['TASK B']
    C --> |TASK B Completed| D['OUTPUT B']
    B --> |TASK A Completed| E['OUTPUT A']
```
**Workloads** There are two types of workloads:
1. I/O bound → It is a workload where the process waiting for the external input or trigger, in this type of workloads CPU core sits ideal and waits for the external interference. 
2. CPU-bound → It is a workload where the process is computing and using CPU cores to transform the input and compute the output, this is the state where CPU cores actually getting used by the process and not sits ideal.

**Multi-threading with threading**
Threads are the sub-process that runs within a single process or single core of CPU and consumes shared resources within the process. 

|Method | Syntax | Description | Example |
| --- | --- | ---- | ---- |
|threading.Thread | threading.Thread(target=function_to_be_invoked, args=(function_args,)) | `threading.Thread` library is used to create a thread in python | ```python threading.Thread(target=sumulate_run,args=(1,2,3))```|
|threading.Thread().start() | threading.Thread(target=function_to_be_invoked, args=(function_args,)).start() | `start()` is used to start the current thread under the main program execution and starting twice the thread will throw runtime exception('thread can be started only once') | ```python thread.Thread(target=sumulate_run, args=(1,2,3)).start()``` |
|threading.Thread().join() | | `join()` is used to mark the thread to be completed first befroe the `main` thread runs, in this case the main thread will wait for the current executing thread to be completed | |

```python
from threading import Thread, current_thread
import time


def simulate_run(value):
    print(f'Running {current_thread().name} and processing value {value}',end='\n')
    time.sleep(1)
    print()
    print(f'Running {current_thread().name} and completed value {value}',end='\n')

def all_processing_completed():
    print('All Processing is Completed from all threads')

thread1 = Thread(target=simulate_run,args=(1,))
thread2 = Thread(target=simulate_run,args=(2,))
thread2.start()
thread1.start()
thread2.join()
#thread1.join()
all_processing_completed()

"""
O/P: -
Running Thread-2 (simulate_run) and processing value 2
Running Thread-1 (simulate_run) and processing value 1

Running Thread-2 (simulate_run) and completed value 2
All Processing is Completed from all threads

Running Thread-1 (simulate_run) and completed value 1
"""
```
**Note → In the above example, the main thread will wait for the thread2 completion, once thread 2 is completed, the main thread will resume its processing without waiting for the threadA to be completed, as only thread B is invoking join.**

**GIL (Global Interpreter Lock)**
GIL is a lock at the interpreter level that allows only one thread to execute the python bytecode. As a consequence the Python library is executing a single bytecode at a time, which make it non-compatible to execute CPU-bound workloads as one thread will execute the workload using single core at once for the applied resources (Single Processing and multi-threading) - where single CPU is core is used however multiple threads can run the single bytecode at a time.

**Shared resources and Synchronization**
In python multithreading where multiple threads use the same resource, therefore a situation can occur when multiple threads can access the resource at the same time and get the inconsistent result due to each other's intervention and may lead to deadlock where one thread will wait for another and vice versa.
To resolve this we use `threading.Lock()` with context manager, that lock the shared resources so that if one thread needs to access that resource then it has to aquire the lock first and process it and in the meantime if another thread comes in for processing it will find the lock is already aquired by another thread, therefore, it will wait for the lock to get released and then process the next instance of the resource by reading the latest result.
```python
from threading import Lock, Thread, current_thread
import time
counter = 0
curr_lock = Lock()
def increment_counter_without_lock():
   global counter
   print(f'Resource is acquired by {current_thread().name} and incrementing value of Counter = {counter} + 1')
   time.sleep(5)
   counter += 1
   print(f'Counter is incremented to {counter} by thread {current_thread().name}')

def increment_counter_with_lock():
   global counter
   with curr_lock:
      print(f'Resource is acquired by {current_thread().name} and incrementing value of Counter = {counter} + 1')
      time.sleep(0.5)
      counter += 1
      print(f'Counter is incremented to {counter} by thread {current_thread().name}')
   print(f'Resource is released by {current_thread().name}')

def completion_of_result():
   global counter
   print(f'Finally all threads executed and value of counter is {counter}')
if __name__ == '__main__':
   threads = []
   for i in range(5):
      thread = Thread(target=increment_counter_without_lock)
      threads.append(thread)
      thread.start()
   for thread in threads:
      thread.join()

   completion_of_result()

"""
O/P: (Without Lock)
Resource is acquired by Thread-1 (increment_counter_without_lock) and incrementing value of Counter = 0 + 1
Resource is acquired by Thread-2 (increment_counter_without_lock) and incrementing value of Counter = 0 + 1
Resource is acquired by Thread-3 (increment_counter_without_lock) and incrementing value of Counter = 0 + 1
Resource is acquired by Thread-4 (increment_counter_without_lock) and incrementing value of Counter = 0 + 1
Resource is acquired by Thread-5 (increment_counter_without_lock) and incrementing value of Counter = 0 + 1
Counter is incremented to 1 by thread Thread-3 (increment_counter_without_lock)
Counter is incremented to 2 by thread Thread-1 (increment_counter_without_lock)
Counter is incremented to 3 by thread Thread-2 (increment_counter_without_lock)
Counter is incremented to 4 by thread Thread-4 (increment_counter_without_lock)
Counter is incremented to 5 by thread Thread-5 (increment_counter_without_lock)
Finally all threads executed and value of counter is 5

O/P: (With Lock)
Resource is acquired by Thread-1 (increment_counter_with_lock) and incrementing value of Counter = 0 + 1
Counter is incremented to 1 by thread Thread-1 (increment_counter_with_lock)
Resource is released by Thread-1 (increment_counter_with_lock)
Resource is acquired by Thread-2 (increment_counter_with_lock) and incrementing value of Counter = 1 + 1
Counter is incremented to 2 by thread Thread-2 (increment_counter_with_lock)
Resource is released by Thread-2 (increment_counter_with_lock)
Resource is acquired by Thread-3 (increment_counter_with_lock) and incrementing value of Counter = 2 + 1
Counter is incremented to 3 by thread Thread-3 (increment_counter_with_lock)
Resource is released by Thread-3 (increment_counter_with_lock)
Resource is acquired by Thread-4 (increment_counter_with_lock) and incrementing value of Counter = 3 + 1
Counter is incremented to 4 by thread Thread-4 (increment_counter_with_lock)
Resource is released by Thread-4 (increment_counter_with_lock)
Resource is acquired by Thread-5 (increment_counter_with_lock) and incrementing value of Counter = 4 + 1
Counter is incremented to 5 by thread Thread-5 (increment_counter_with_lock)
Resource is released by Thread-5 (increment_counter_with_lock)
Finally all threads executed and value of counter is 5
"""
```
**Daemon Thread is the non-critical thread that can run in the back-ground for the entire lifecycle of the application indefinitely and can shut down once the entire application logic is completed.**
Below is the example where we will first show the non-daemon process running as a thread runner task will run indepinetely and stops the application from completing.
```python
from threading import Thread, Lock, current_thread
import time
counter = 0
curr_lock = Lock()
def run_simulate():
    global counter
    with curr_lock:
        print(f'Current counter = {counter} acquired by {current_thread().name}')
        time.sleep(1)
        counter+=1
        print(f'Counter value is incremented to {counter} by {current_thread().name}')
    print(f'Lock released by {current_thread().name}')

def processing_background():
    
    while True:
        print('This is a non-critical processing and shouldn\'t prevent the application from shutting down')
        time.sleep(10)

def procesing_normal():
    print('Completed processing for the entire application')

if __name__ == '__main__':
    worker_threads = []
    for _ in range(0,5):
        thread = Thread(target=run_simulate)
        thread.start()
        worker_threads.append(thread)
    for t in worker_threads:
        t.join()
    procesing_normal()
    time.sleep(10)
    health_check_thread = Thread(target=processing_background, daemon=True)
    health_check_thread.start()

"""
O/P: (Without `daemon=True`
Program run under infinite loop
"""

"""
O/P: (With deamon=True)
Program runs and only once execute daemon thread process and exit the application
Current counter = 0 acquired by Thread-1 (run_simulate)
Counter value is incremented to 1 by Thread-1 (run_simulate)
Lock released by Thread-1 (run_simulate)
Current counter = 1 acquired by Thread-2 (run_simulate)
Counter value is incremented to 2 by Thread-2 (run_simulate)
Lock released by Thread-2 (run_simulate)
Current counter = 2 acquired by Thread-3 (run_simulate)
Counter value is incremented to 3 by Thread-3 (run_simulate)
Lock released by Thread-3 (run_simulate)
Current counter = 3 acquired by Thread-4 (run_simulate)
Counter value is incremented to 4 by Thread-4 (run_simulate)
Lock released by Thread-4 (run_simulate)
Current counter = 4 acquired by Thread-5 (run_simulate)
Counter value is incremented to 5 by Thread-5 (run_simulate)
Lock released by Thread-5 (run_simulate)
Completed processing for the entire application
This is a non-critical processing and shouldn't prevent the application from shutting down
This is a non-critical processing and shouldn't prevent the application from shutting down
This is a non-critical processing and shouldn't prevent the application from shutting down
This is a non-critical processing and shouldn't prevent the application from shutting down
This is a non-critical processing and shouldn't prevent the application from shutting down
Process finished with exit code 0

"""
```

**Thread safe Communication - Queues** (Producer and Consumer)
```python
from queue import Queue
from threading import Thread,current_thread

def producer(queue, n):
    print(f'Started thread with {current_thread().name}')
    for i in range(0, n):
            queue.put(f'Payload with count value_{i} inserted by {current_thread().name}')
    print(f'{current_thread().name} has completed its execution')

def consumer(queue):
    print(f'Consumer thread started {current_thread().name}')
    while True:
        try:
            cur = queue.get(timeout=3)
            print(f'Processed {cur} value from producer.. by {current_thread().name}')
        except Exception:
            print('Queue is empty')
            break

def demaon_thread_task():
    print('All process completed successfully')

if __name__ == '__main__':
    queue = Queue()
    producer_thread_a = Thread(target=producer,args=(queue,10))
    producer_thread_b = Thread(target=producer,args=(queue,10))

    consumer_thread_a = Thread(target=consumer,args=(queue,))
    consumer_thread_b = Thread(target=consumer,args=(queue,))

    producer_thread_a.start()
    producer_thread_b.start()
    consumer_thread_a.start()
    consumer_thread_b.start()

    producer_thread_a.join()
    producer_thread_b.join()
    consumer_thread_a.join()
    consumer_thread_b.join()

    demaon_thread_task()

"""
O/P:
Started thread with Thread-1 (producer)Started thread with Thread-2 (producer)Consumer thread started Thread-3 (consumer)

Thread-1 (producer) has completed its execution
Consumer thread started Thread-4 (consumer)
Processed Payload with count value_0 inserted by Thread-1 (producer) value from producer.. by Thread-4 (consumer)
Processed Payload with count value_1 inserted by Thread-1 (producer) value from producer.. by Thread-4 (consumer)
Processed Payload with count value_2 inserted by Thread-1 (producer) value from producer.. by Thread-4 (consumer)
Processed Payload with count value_3 inserted by Thread-1 (producer) value from producer.. by Thread-4 (consumer)
Processed Payload with count value_4 inserted by Thread-1 (producer) value from producer.. by Thread-4 (consumer)
Processed Payload with count value_5 inserted by Thread-1 (producer) value from producer.. by Thread-4 (consumer)
Processed Payload with count value_6 inserted by Thread-1 (producer) value from producer.. by Thread-4 (consumer)
Processed Payload with count value_7 inserted by Thread-1 (producer) value from producer.. by Thread-3 (consumer)
Processed Payload with count value_8 inserted by Thread-1 (producer) value from producer.. by Thread-3 (consumer)
Processed Payload with count value_9 inserted by Thread-1 (producer) value from producer.. by Thread-3 (consumer)

Thread-2 (producer) has completed its execution
Processed Payload with count value_0 inserted by Thread-2 (producer) value from producer.. by Thread-3 (consumer)Processed Payload with count value_1 inserted by Thread-2 (producer) value from producer.. by Thread-4 (consumer)
Processed Payload with count value_2 inserted by Thread-2 (producer) value from producer.. by Thread-4 (consumer)

Processed Payload with count value_3 inserted by Thread-2 (producer) value from producer.. by Thread-4 (consumer)
Processed Payload with count value_4 inserted by Thread-2 (producer) value from producer.. by Thread-4 (consumer)Processed Payload with count value_5 inserted by Thread-2 (producer) value from producer.. by Thread-3 (consumer)
Processed Payload with count value_6 inserted by Thread-2 (producer) value from producer.. by Thread-3 (consumer)
Processed Payload with count value_7 inserted by Thread-2 (producer) value from producer.. by Thread-3 (consumer)
Processed Payload with count value_8 inserted by Thread-2 (producer) value from producer.. by Thread-3 (consumer)
Processed Payload with count value_9 inserted by Thread-2 (producer) value from producer.. by Thread-3 (consumer)

Queue is empty
Queue is empty
All process completed successfully
"""

```
**Signaling the event**
It is similar to wait and notify so that in a multithreaded environment we can avoid deadlock scansion where one thread is waiting for another the same thread is waiting for the previous one.
```python
import time
from threading import Thread, current_thread, Event

stop_event=  Event()

def operational_task():
    while not stop_event.is_set():
        print(f'{current_thread().name} is operating....')
        if stop_event.wait(timeout=1):
            print(f'{current_thread().name} is interrupted to wait..')
            break
    print('processing Completed...')


if __name__ == '__main__':
    thread = Thread(target=operational_task)
    thread.start()
    time.sleep(3)
    print('This is clean-up')
    time.sleep(2)
    time.sleep(5)
    print('Threaded Halted 1')
    stop_event.set() ## Once the set is flag to True, the thread execution stops. Enabling by using clear() won't resumes the thread execution
    

"""

O/P:
Thread-1 (operational_task) is operating....
Thread-1 (operational_task) is operating....
Thread-1 (operational_task) is operating....
This is clean-up
Thread-1 (operational_task) is operating....
Thread-1 (operational_task) is operating....
Thread-1 (operational_task) is operating....
Thread-1 (operational_task) is operating....
Thread-1 (operational_task) is operating....
Thread-1 (operational_task) is operating....
Thread-1 (operational_task) is operating....
Threaded Halted 1
Thread-1 (operational_task) is interrupted to wait..
processing Completed...
Thread Resumes 2
Threaded Halted 2
"""
```

**Multiprocessing**
As we discussed earlier, multithreading is the process of running multiple threads under a single process that uses a single CPU core, however, in the CPU-bound workloads where we need to run the heavy processes like machine learning model training and heavy computation we may need more CPU cores to work in parallel to get the better and fast output. However, we know because of GIL (Global Interpreter Lock) the python's bytecode can run the process once at a time; to overcome this, we have multiprocessing where each process has its own virtual environment and GIL to process in a true parallel manner.
It is crucial to use `if __name__ == '__main__':`, as this acts as the controller to govern the execution of the process, however, without this block each process can consume indefinetly resuources and may lead to memory leak.

```python
import multiprocessing

def heavy_computation(process_name):
    print(f'Starting Computation with proces {process_name}')
    sum = 0
    for i in range(100_000_000):
        sum += i
    print(f'Sum Computed is {sum} from process {process_name}')

def common_consolidation():
    print('This is common Code')


if __name__ == '__main__':
    process_1 = multiprocessing.Process(target=heavy_computation,args=('A',))
    process_2 = multiprocessing.Process(target=heavy_computation,args=('B',))

    process_1.start()
    process_2.start()
    process_1.join()
    process_2.join()
    common_consolidation()

"""
O/P:
Starting Computation with proces B
Starting Computation with proces A
Sum Computed is 4999999950000000 from process A
Sum Computed is 4999999950000000 from process B
This is common Code
"""
```

It is not possible to manually identify the number of cores and create as many processes as the cores in real-practice, therefore we use process pool in python with context-manager which identifies the number of cores and creates as many processes as required within the pool.

```python
import multiprocessing

def heavy_computation(process_name, numbers):
    print(f'Starting Computation with for process {process_name} and chunk')
    sum = 0
    for i in range(0, len(numbers)):
        sum += numbers[i]
    print(f'Sum Computed by process {process_name} is {sum} for chunk')
    return sum

def common_consolidation(result):
    total_sum = 0
    for r in result:
        total_sum += r
    return total_sum



if __name__ == '__main__':
    numbers = [[i for i in range(0,1000)],[i for i in range(1000, 30000)]]
    arguments_val = [(i, numbers[i]) for i in range(len(numbers))]
    with multiprocessing.Pool(processes=3) as pool:
        result = pool.starmap(heavy_computation, arguments_val)
        print(result)

    print(f'Total Sum = {common_consolidation(result)}')

"""
O/P:
Starting Computation with for process 0 and chunk
Sum Computed by process 0 is 499500 for chunk
Starting Computation with for process 1 and chunk
Sum Computed by process 1 is 449485500 for chunk
[499500, 449485500]
Total Sum = 449985000
"""
```
**Inter-process communication**
In a real world scenario, a process needs to be intercommunicated, where one process can compute the result and send the computed result to another process for further processing.
For enabling inter-process communication, we have Queue for multiprocessing.
```python
import multiprocessing


def computation(process_name, chunk_file, queue):
    print(f'Starting computation and processing the data from process {process_name}')
    for i in range(0, len(chunk_file)):
        queue.put(f'File Content_{chunk_file[i]}')


def aggregator(process_name, queue):
    print(f'Started aggregating the chunk from process {process_name}')
    while True:
        try:
            content = queue.get(timeout=3)
            print(f'Content {content} processed...')
        except Exception as ex:
            print('No more elements left for processing...')
            break

def final_processing():
    print('All processes completed successfully...')

if __name__ == '__main__':
    with multiprocessing.Manager() as manager:
        queue = manager.Queue()
        files_simulate = [[i for i in range(0, 10)], [i for i in range(20, 30)]]

        args_val = [(i,files_simulate[i], queue) for i in range(0, len(files_simulate))]

        with multiprocessing.Pool() as pool:
            results = pool.starmap(computation,args_val)

        args_val = [(i, queue) for i in range(0,3)]
        with multiprocessing.Pool() as pool:
            results = pool.starmap(aggregator,args_val)
        final_processing()


"""
O/P:
Starting computation and processing the data from process 0
Starting computation and processing the data from process 1
Started aggregating the chunk from process 0
Content File Content_0 processed...
Content File Content_1 processed...
Content File Content_20 processed...
Content File Content_21 processed...
Content File Content_2 processed...
Content File Content_22 processed...
Content File Content_3 processed...
Content File Content_4 processed...
Content File Content_23 processed...
Content File Content_5 processed...
Content File Content_6 processed...
Content File Content_7 processed...
Content File Content_24 processed...
Content File Content_8 processed...
Content File Content_9 processed...
Content File Content_25 processed...
Content File Content_26 processed...
Content File Content_27 processed...
Content File Content_28 processed...
Content File Content_29 processed...
Started aggregating the chunk from process 1
Started aggregating the chunk from process 2
No more elements left for processing...
No more elements left for processing...
No more elements left for processing...
All processes completed successfully...
"""
```
### AsyncIO
AsyncIO enables asynchronous programming in python by using cooperative multitasking and event loop to manage multiple i/O-bound tasks efficiently in single thread.

**Scenario**

In a single-threaded application which is I/O-bound heavy the multiple operations like client request to server and waiting for the response from the server, or db calls for fetching the data, network API call etc can be delayed and halt the application for some time (~2 seconds), but if there are hundreds or thousands of the request this minimal time can add up to significant waiting time for the entire application and the cores of CPU remains ideal for that interval of time, therefore we need a mechanism to utilize that time so that ideal time of the CPU can be consumed effeciently, we can't acheive this using multi-threading or multiprocessing as single core will be linked to operating system and OS controls the threads using GIL which leads one thread to execute and complete before another thread pick up the task (preemptive scheduling). So we need an async process within the thread to overcome this scenario and make the application performant.

**Cooperative Scheduling** → AsyncIO works on the principal of cooperative scheduling where if one function is waiting for I/O, another function can be picked up to perform the operation and once I/O is received by the previous function, it resumes its execution.

**Event Loop** → It manages the async operations and different functions or async tasks so that if one function executes and wait for I/O it will notify the event loop about the waiting state and event loop in return will invoke or start the execution of another task that is ready, basically it manages the execution of the different tasks within the event loop without pausing the main thread. We use `asyncio.run()` to start an event loop for executing async operation.

**Coroutines and await** → Coroutine is a special type of function in python that is defined using `async def` and getting invoked with `asyncio.run()` or `await`.

```python
import asyncio


async def compute_value():
    print('Co-routine started for compute_value')
    await asyncio.sleep(10)
    print('Co-routine completed for compute_value')

async def another_function():
    print('Co-routine started for another function')
    await compute_value()
    print('Co-routine completed for another function')

async def main():
    await another_function()

if __name__ == '__main__':
    asyncio.run(main())

"""
O/P:
Co-routine started for another function
Co-routine started for compute_value
Co-routine completed for compute_value
Co-routine completed for another function
"""
```
**Concurrent AsyncIO**
As discussed earlier, `async` coroutines controlled by the event loop can perform context switching of the tasks, which can run concurrently by the event loop based on the event provided by the function regarding await and resumes once await completed. `asyncio.gather()` is an event loop aggregator where we can pass multiple coroutines so that if one coroutine pauses or waiting for I/O, in the meantime another coroutine that is ready can be executed, therefore using this context switching between the task make the process entirely asynchronous, without `asyncio.gather()` if we use an array of coroutines to execute the tasks under main, then each of the tasks will be executed in a synchronous manner inspite of it is defined as `async def` and `await`.  

**Features**

- Ordering of the execution → Suppose the first coroutine takes more time to get executed and complete its execution; therefore, the ordering of the results will also be determinstic i.e., the result of coroutine appearing at the 0th index of the `asyncio.gather()` will always be captured at the 0th index of the result, irrespective of the time take for it to be completed.  
- Returning exceptions in batches -> `asyncio.gather(..,return_exceptions=True)` is a keyword argument in gather function where it tells the event loop to complete all the execution and capture the exception gracefully and return it as a part of result, rather than failing due to exception and halting the exection of another coroutine later in the list.

```python
import asyncio
async def ekyc_client():
   print('E-KYC process started for Client')
   await asyncio.sleep(10) ## Call this in the first order in gather() which takes maximum time
   return 'E-KYC process completed for Client'


async def account_onboard():
   print('Onboarding client')
   await ekyc_client()
   return 'Onboarding Completed'

async def pay_intrest():
   print('Adding Intrest to the Client account')
   await asyncio.sleep(5)
   raise ZeroDivisionError('Account Balance is Zero, so no interest is paid')

async def request_statement():
   print('Statement Request for the Client')
   await asyncio.sleep(3)
   return 'Statement Request sent successfully to client email'

async def main_agg():
   results = await asyncio.gather(
      account_onboard(),
      pay_intrest(),
      request_statement(),
      return_exceptions=True
   )
   return results

if __name__ == '__main__':
   result = asyncio.run(main_agg())
   print(result)
"""

O/P:
Onboarding client
E-KYC process started for Client
   Adding Intrest to the Client account
Statement Request for the Client
   ['Onboarding Completed', ZeroDivisionError('Account Balance is Zero, so no interest is paid'), 'Statement Request sent successfully to client email']
"""
```

### Concurrency Model Trade-offs
So far we have discussed the three types of a concurrency model: 
- multiprocessing
- multithreading
- asyncio

Each of the concurrency model is the best fit for different types of workloads, i.e., multiprocessing is well suited for the CPU-bound workloads where CPU performs heavy operations and needs to be executed parallel using isolated memory space and individual GIL using multiple CPU cores, for I/O bound workloads multithreading and asyncio are well suited where one thread or coroutine can wait for another coroutine or thread to complete its task under shared memory space using single CPU cores.

| Scenario                     | Workload Type | Recommended Tool  | Why                                                                                                                                       | Tradeoff                                                          |
|------------------------------|---------------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| Heavy Computation            | CPU-bound     | `multiprocessing` | It uses isolated memory space and individual GIL to run truly parallel                                                                    | High memory RAM, more CPU cores, slow start-up                    |
| High Concurrency Network I/O | I/O bound     | `asyncio`         | Hundreds and Thousands of async functions can run cooperatively under the single thread therefore using shared memory and single CPU core | Synchornous process can't be invoked under async functions        |
| Simple I/O                   | I/O bound     | `multithreading`  | Simpler than asyncio and OS manages creation and exection flow of the threads                                                             | Deadlock or Livelock has to be handled by the developer carefully |

**Important Questions** 
**1. Which expression is invalid syntax inside an async def function?**
Answer -> `await asyncio.sleep(1)`, `return await other_coroutine()`, `yield await other_coroutine()`, `return (await other_coroutine(), await other_coroutine())`
All these forms are valid. You can await in a return statement, yield the result of an await, or await multiple times in a tuple construction. Python’s await is an expression that evaluates to a value, so it can be used almost anywhere an expression is valid.

**2. If func1 is a synchronous function and func2 is an asynchronous coroutine, which call below is valid?**
Answer → Calling func1() inside func2. You can call standard synchronous functions from within an async coroutine (Option C), though they will block the loop.

**3. What is the issue in this aiohttp code snippet?**
```python
import aiohttp
async def fetch(url):
    session = aiohttp.ClientSession()
    response = await session.get(url)
    return await response.text()
```
Answer → The session is created but never closed, leading to resource leaks. `aiohttp.ClientSession` holds connection pools. It must be closed explicitly or, preferably, used within an async with context manager. Leaving it open can cause “Unclosed client session” errors and leak file descriptors.

**4. Review the code below. What is the value of total_time?**
```python
import asyncio
import time
async def do_work(n):
    await asyncio.sleep(n)

async def calc():
   start = time.time()
   result = await asyncio.gather(do_work(1), do_work(3), do_work(2))
   total_time = time.time() - start
```
Answer → Approximately 3 seconds (max of 1, 3, 2). `gather` runs the tasks concurrently. The total time taken is dictated by the longest running task in the group. In this case, 3 seconds.

**5. What is a race condition in the context of threading that asyncio generally helps avoid?**
Answer → Unpredictable variable modification due to pre-emptive context switching. The OS pre-emptively schedules threads; the switch can happen at any bytecode instruction, potentially corrupting the shared state if locks aren’t used. `asyncio` uses cooperative multitasking: context switches only happen at explicit await points, making state management much more predictable and often removing the need for locks in simple cases.

### Advances Functions and Decorators
Higher-order wrapper function can be treated as a python object where it can be passed into another function.

Function as a primary object:
```python
def add(n1, n2):
    return n1+n2
def subtract(n1, n2):
    return n1-n2

def mul(n1, n2):
    return n1*n2

def divide(n1, n2):
    if n2 <= 0:
        raise ZeroDivisionError('Cannot divide by Zero')
    return n1/n2

operations = {
    "add":add,
    "subtract":subtract,
    "multiply":mul,
    "divide":divide
}

def execute(func, val1, val2):
    result = func(val1,val2)
    print(f'Executed Operation {func} on values {val1}, {val2} and result = {result}')
    return result

print(execute(operations['subtract'],1,2))
"""
O/P:
Executed Operation <function subtract at 0x10de06020> on values 1, 2 and result = -1
-1
"""
```
**Wrappers** is the function in python that encloses another function within it. It is used to return the inner function as object and take arbitary values to apply the operation of the inner function on the variable assigned to it.
```python
def apply_operation(func):
    print(f'Outer Function Operation setup for {func.__name__}')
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

print(addition_op(1,2))
print(sub_op(1,2))

"""
O/P:
Outer Function Operation setup for add
Outer Function Operation setup for subtract
Applying Operation add
Result Computed for add and result is 3
3
Applying Operation subtract
Result Computed for subtract and result is 1
1
"""
```
**The Identity Issue**
However the problem with the inner enclosed function is that it looses its metadata information like name will be returned as the `inner` function name, and the orignial name of the function (target) will be lost.
```python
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


"""
O/P:
Original Name of Function `add` is add
Wrapper Name of Function `add` is operate
Original Name of Function `subtract` is subtract
Wrapper Name of Function `subtract` is operate
"""
```
**Decorator and Metadata problem handling**
As we know decoarator is a outer level nested functions that returns the wrapper function where actual implementation exists, however this is used with `@` on top of the invoking function to validate or log the generic logic for any function on which it is getting called. 
```python
import functools


def validate_positive(target_func):
    @functools.wraps(target_func)
    def wrapper(*args,**kwargs):
        for a in args:
            if not isinstance(a,int) or a <= 0:
                raise ValueError('Number should be positive')
        for k,v in kwargs.items():
            if not isinstance(v,int) or v <= 0:
                raise ValueError('Number should be positive')
        return target_func(*args,**kwargs)
    return wrapper


@validate_positive
def divide(a,b):
    return a/b

print(divide(1,1))
print(divide(a=1,b=1))
"""
O/P:
1.0
1.0
"""
```
**Decorator with Parameters**
Decorator with parameters is used to handle more generic logic like retries on top of the function that is getting failed and user can pass the number of re-tries, it is called as factory decorator.
```python
import functools
import time


def retires(attempts):
    def decorator(target_func):
        @functools.wraps(target_func)
        def wrapper(*args,**kwargs):
            curr_attemp = 0
            exponential_delay = 1
            while curr_attemp < attempts:
                try:
                    result = target_func(*args,**kwargs)
                    return result
                except Exception as ex:
                    print(f'Warning:: {curr_attemp} failed retrying...')
                    curr_attemp += 1
                    exponential_delay *=2
                    time.sleep(exponential_delay)
                    if curr_attemp == attempts:
                        print(f'All reties {attempts} failed. Check Network Settings')
                        raise

        return wrapper
    return decorator


@retires(attempts=2)
def divide(a,b):
    return a/b


print(divide(1,2))
print(divide(1,0))
"""
O/P:
0.5
Warning:: 0 failed retrying...
Warning:: 1 failed retrying...
Traceback (most recent call last):
  File "/Users/rohitraj/IdeaProjects/python_practice/src/grokking/python/evaluate.py", line 34, in <module>
    print(divide(1,0))
          ^^^^^^^^^^^
  File "/Users/rohitraj/IdeaProjects/python_practice/src/grokking/python/evaluate.py", line 13, in wrapper
    result = target_func(*args,**kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/rohitraj/IdeaProjects/python_practice/src/grokking/python/evaluate.py", line 30, in divide
    return a/b
           ~^~
ZeroDivisionError: division by zero
All reties 2 failed. Check Network Settings
"""
```

**Custom Context Manager**
Creating a Custom Context manager involves the definition of dunder methods `__enter__`, `__exit__`, where the initialization and tear-down logic is written.
```python
class MyContext:

    def __init__(self,name):
        self.name = name

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __enter__(self):
        self.name = self.name.upper()
        print('Enter into My Context Logic')
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None and exc_val is None and exc_tb is None:
            return True
        print(exc_type,exc_val,exc_tb)
        return False # Propagets the Error so that further exection can be blocked outside the with block. (Setting it to `True` will assume that at exit the error has been handled


with MyContext('rohit') as mc:
    print(f'Handling Inside Context {mc.name}')
    if mc.name == 'ROHIT':
        raise ValueError('Error in Number')
    else:
        print(mc.name)
    print('Execution is Completed')
print('Outside with Block')


"""
O/P:
Enter into My Context Logic
Handling Inside Context ROHIT
<class 'ValueError'> Error in Number <traceback object at 0x13705f240>
Outside with Block
"""
```

**Important Questions**

**1. In this manual wrapper example, why does the final line produce a TypeError?**
```python
def add(a, b):
    return a + b

def logger(func):
    def wrapper():
        print("Calling function...")
        return func()
    return wrapper

add = logger(add)
add(5, 10)
```
Answer → The wrapper function inside logger is not defined with *args and **kwargs, so it cannot accept the arguments (5, 10) passed to add.
The new add (which is actually wrapper) is defined as def wrapper(). It accepts zero arguments. However, we try to call it add(5, 10). Python raises a TypeError because the wrapper’s signature does not match the call. A proper wrapper should accept *args and **kwargs to handle any arguments the original function might expect.

**2. What is the correct order of execution for stacked decorators?**
```python
def decorator_a():
   # Assuming it is a decorator
   pass

def decorator_b():
   # Assuming it is a decorator
   pass

@decorator_a
@decorator_b
def my_func():
    pass
```
Answer → decorator_a wraps decorator_b, which wraps my_func. When called, logic usually flows A -> B -> func -> B -> A.
Decorators are applied from bottom to top (inner to outer). my_func is passed to decorator_b, and the result of that is passed to decorator_a. This results in decorator_a being the outermost layer.

**3. Consider this custom context manager. What happens when the code runs?**
```python
class MyContext:
    def __enter__(self):
        print("Enter")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exit")
        return False # Propagate error

with MyContext():
    print("Inside")
    raise ValueError("Oops")
    print("End Inside")
```
Answer → Prints: "Enter", "Inside", "Exit", then crashes with ValueError. "End Inside" is skipped.
The flow is:
```text
__enter__ runs ("Enter").
Body runs ("Inside").
ValueError is raised.
"End Inside" is skipped.
__exit__ runs immediately ("Exit").
__exit__ returns False, so the exception continues to bubble up, crashing the program.
```

### Python rumtime
There are many metadata methods through which we can do interospection of the python runtime.

**`globals()`** This is used to return the list of all the attribute details, imports and other functions defined in the class on which globals() is invoked, it returns the dictionary.
**`getattr()`** This is a dynamic way to access the attribute of an object.
```python
class UserConfig:
    namespace = globals()
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def validate_age(self):
        return self.age < 18

if __name__ == '__main__':
    uc = UserConfig('Rohit',34)
    name = getattr(uc,'name','UNKNOWN')
    age = getattr(uc,'age','UNKNOWN')
    salary = getattr(uc,'salary','UNKNOWN')
    print(f'User Name {name} of age = {age} and Salary is {salary}')

"""
O/P:
User Name Rohit of age = 34 and Salary is UNKNOWN
"""
```
**setattr** This is used to set the value to the object dynamically, either the new value or modifying existing attribute.
```python
class UserConfig:
    namespace = globals()
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def validate_age(self):
        return self.age < 18

if __name__ == '__main__':
    uc = UserConfig('Rohit',34)
    ## Setting Salary
    setattr(uc,'salary',10000)
    name = getattr(uc,'name','UNKNOWN')
    age = getattr(uc,'age','UNKNOWN')
    salary = getattr(uc,'salary','UNKNOWN')
    print(f'User Name {name} of age = {age} and Salary is {salary}')

"""
O/P:
User Name Rohit of age = 34 and Salary is 10000
"""
```
**hasattr** and **delattr** These two metadata function is used to check and delete the attribute over an object, this is basically a sanitization operations.
```python
class UserConfig:
    namespace = globals()
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def validate_age(self):
        return self.age < 18

if __name__ == '__main__':
    uc = UserConfig('Rohit',34)
    ## Setting Salary
    setattr(uc,'salary',10000)
    name = getattr(uc,'name','UNKNOWN')
    age = getattr(uc,'age','UNKNOWN')
    salary = getattr(uc,'salary','UNKNOWN')
    print(f'User Name {name} of age = {age} and Salary is {salary}')
    ## Checking and Removing 'Salary' attribute, considering it is a sensitive informaiton
    if hasattr(uc,'salary'):
        delattr(uc,'salary')
    salary = getattr(uc,'salary','UNKNOWN')
    print(f'User Name {name} of age = {age} and Salary is {salary}')

"""
O/P:
User Name Rohit of age = 34 and Salary is 10000
User Name Rohit of age = 34 and Salary is UNKNOWN
"""
```
### Automatic Registry
Registring the different types of Sub-class automatically under a Registry so that if the sub-class is created using the parent class then it will be automatically be available for access to the user, just by passing name.
```python
class RegistryMeta(type):
   _registry = {}
   def __new__(cls, name, bases, attrs):
      print(f'Invoking for {name},{bases} and {attrs}')
      new_class = super().__new__(cls,name,bases, attrs)

      if name != 'PaymentProcessor':
         cls._registry[name] = new_class
      return new_class

class PaymentProcessor(metaclass=RegistryMeta):
   def process(self): pass

class PayPal(PaymentProcessor):
   def process(self):
      print('Paypal Processor')

class Swift(PaymentProcessor):
   def process(self):
      print('Swift Payment Processor')

class Paytm(PaymentProcessor):
   def process(self):
      print('Paytm Payment Processor')

print(f'Available Payment Modes {RegistryMeta._registry.keys()}')

invoke_processor = RegistryMeta._registry['Paytm']
invoke_processor().process()

"""

O/P:
Invoking for PaymentProcessor,() and {'__module__': '__main__', '__qualname__': 'PaymentProcessor', 'process': <function PaymentProcessor.process at 0x10e29cc20>}
Invoking for PayPal,(<class '__main__.PaymentProcessor'>,) and {'__module__': '__main__', '__qualname__': 'PayPal', 'process': <function PayPal.process at 0x138502480>}
Invoking for Swift,(<class '__main__.PaymentProcessor'>,) and {'__module__': '__main__', '__qualname__': 'Swift', 'process': <function Swift.process at 0x1385011c0>}
Invoking for Paytm,(<class '__main__.PaymentProcessor'>,) and {'__module__': '__main__', '__qualname__': 'Paytm', 'process': <function Paytm.process at 0x138500860>}
Available Payment Modes dict_keys(['PayPal', 'Swift', 'Paytm'])
Paytm Payment Processor

"""
```
