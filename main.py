"""

Data Type Example Description

int ==> 5, -10, 0 Whole numbers (positive or negative)

float ==> 3.14, -0.5, 2.0 Decimal numbers

str ==> "Hello", 'Python' Text (enclosed in quotes)

bool ==> True, False Boolean (True/False)

list ==> [1, 2, 3], ["a", "b"] Ordered, mutable collection

tuple ==> (1, 2, 3), ("a", "b") Ordered, immutable collection

dict ==> {"name": "Alice", "age": 25} Key-value pairs

set ==> {1, 2, 3} Unordered, unique elements

"""

x = 10
y = 5.5 
name = 'Alam Bhai'
is_student = True
print(f"The data typeof x={x} is :{type(x)}\nThe data type of  y={y} is :{type(y)}\nThe data type of  name={name} is :{type(x)}\nThe data type of  is_student={is_student} is :{type(is_student)}")

print(f"Division Operator: 5/2={5/2}")
print(f"Floor/Integer Division Operator: 5//2={5//2}")
print(f"Exponential Operator: 5***3={5**3}")
print(f"Modulus(It finds out the remainder of a divisoin between integers) Oparator: 5%2={5%2}")
print(f"Equality Oparator:x>5 and y<10 : {x>5 and y<10}")
print(f"Not Equality Oparator:x>5 or y<10 : {x>5 or y<10}")

n1 =int(input("Enter the first number:"))
n2 =int(input("Enter the second number:"))
print(f"The sum of n1={n1} and n2={n2} is = { n1+n2}")