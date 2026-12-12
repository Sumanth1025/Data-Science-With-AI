\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_17/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
Python class notes
**Data Types**

Dictionaries : It is the collection of key value pairs.

It is a mutable data type so we can add, delete and update the data.

we can execute the dictionary in the form of {'keys':'values'}.



dict.items() To print all keys and values in the form of list

dict.keys() To print all the keys in the form of list

dict.value() To print all the values in the form of list

dict.pop() To delete the exact key and value pair



ex: a={'keys':'values'}

&#x20; \_  print(a)

ANS:{'keys':'values'}



ex:

&#x09;f={'name':'uma', 'bankid':'ICICI25674','amount':5000}

&#x09;f\['amount']+=500

&#x09;print(f)





sets:

what is a set,

the data should not contain any duplicate values in it is called as sets.

It shows in the form of {}

Union: It prints all values from both sets. Symbol: |.

Intersection: It prints common values from both sets. Symbol: \&.
Difference: Set A - Set B It prints all elements from set A and removes common elements and set B elements.

Symmetric Difference: It removes the common values from both sets and print the remaining from both sets.





\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_18/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Set:

&#x09;set store unique values

&#x09;set store only immutable/ non changeable elements.



why the order in set does not change for number but change for characters/string. Because set store values/ objects based on their hash values.

And for numbers the hash values are themselves



dictionary:

it is also a sequence but it stores values in the form of key and value pairs.



**why the order is not changing in dictionary even through it is unordered?**

Dictionary stored the values in it the order of the keys inserted in to the dictionary.

FrozenSet:

&#x09;it is a set which cannot be changed after its creation.

Note: When do we use tuple or frozenset.

&#x20;     we use them when we want to store values which should not be changed.

&#x09;

&#x09;eg: founder of an company







\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_20/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_





# **Data Type conversion VS Data Type casting:**





### Type Conversion:

&#x09;The automatic assigning of data type when we perform operation between two different data types is called Type Conversion. Type conversion only possible between supportive data type.

&#x09;



### Type Casting:

&#x09;Here the user change the data type of an object manually. We use data type function to type cast one data object into another data object.

&#x09;Here also type casting can happen only between supportive objects.









### Dynamically Typed :

&#x09;Here we don't have to mention the type of the value we are passing them into our program, we can just pass the values and python automatically assigns data type to the based on the values.







### range() and len() functions:

#### &#x09;range():

&#x09;		It is used to generate numbers. It takes three values start, stop and step.

&#x09;	Syntax: range(start, stop, step)

&#x09;	Start: From which number to generate.

&#x09;	Stop: Until which number to generate.

&#x09;	Step: How many values to jump.





\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_21/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



## Mutable/changable and Immutable/non changable

### Object:

##### Mutable Object:

&#x09;Object which can be edited after they created.

##### Immutable Object:

&#x09;Object which can't be edited after they created.



Immutable:					Mutable:

Integer						List

float						set

complex						dictionary

tuple

string





Logical

Identity

Membership

Bitwise

warlus





Note:

&#x09;Operator we use to check Immutable and Mutable is +=.

&#x09;

Input() function:

&#x09;This function is used to pass the values into my program after the execution of the program.



\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_22/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



Operators:

&#x09;operator is a symbol that performs some action between one or more then one objects.

Types of operators:



Arithmetic:

&#x09;These operator are used to perform mathematical operations in our program.

&#x09;operators:+,-,\*,/,//,%,\*\*.



Assignment:

&#x09;This are used to assign a value to a variable.



Comparison/relational:

&#x09;Two compare values of two objects and they return Boolen value as an output.



\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_23/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_





## Logical Operators:

&#x09;			It is used to evaluate one or more than one condition at once.

&#x09;			Operators: and, or, not

### AND True Table:



con1	con2	result

True	True	True

True	False	False

False	True	False

False	False	False









### OR True Table:



con1	con2	result

True	True	True

True	False	True

False	True	True

False	False	False





### NOT True Table:



con1	result

True	False

False	True





## Identity operator:

&#x09;				These operators are used to check wheather two variables are pointing to the same object or not.

&#x09;				operator: is, is not







## Membership operator:





&#x09;				These are used to check whether an object is a member of sequence or not.

&#x09;				Operations: in, in not.







\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_27/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



## Binary Operator:

&#x09;



number			binary

&#x20; 1			 0001

&#x20; 2			 0010

&#x20; 3			 0011

&#x20; 4			 0100

&#x20; 5			 0101

&#x20; 6			 0110

&#x20; 7			 0111

&#x20; 8			 1000

&#x20; 9			 1001

&#x20; 10			 1010







Bitwise \&(AND):

&#x09;It comperes two binary values and return 1 when both binary values are 1.

Bitwise |(OR):

&#x09;It compare two binary values and return 1 when atleast 1 of the binary values is 1.



Bitwise <<(left shift):

&#x09;Number << n



formula : number\*2\*\*n





Bitwise >>(right shift):

&#x09;Number >> n



formula : number//2\*\*2



Bitwise Not(\~):

&#x09;-6 = 2'compliment of (6).

&#x09;2'compliment = 1's compliment + 1.



formula = -(n+1)





Tasks:

3<<3

4<<6







6>>2

2>>2





\~9,\~8,\~-4





Bitwise (XOR)(^):

&#x09;It return 1 when the both the bits are different, otherwise 0.

eg: 5^6



5 = 0101

6 = 0110

ANs=0011

ans=3









walrus operator:

&#x09;It is used to assign an object and pass it into an operations in the same line.

Symbol: (:=)



\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_28/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



Indexing and Slicing:



Index numbers: For an ordered sequence, each elemet in the seq is assigned with a number based on it position, while we run the program.



since the index numbers of any ordered seq are starting from 0 so we can python does zero based indexing.



For n elements the possible index values are 0 to n-1.



Accessing or editing elements in a sequence using index number is called indexing



Indexing done by using positive numbers is called positive indexing.



Here the indexing is done using -ve numbers and the elements are accessed from the end.



It is using of nested indexing inside sequence of sequence.



Slicing:It is used to access or edit multiple



\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_29/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



### Tuple packing and unpacking:



&#x09;Packing: When we pass multiple objects to a variable, python by default packs them into a tuple.



&#x09;Unpacking: Using multiple variables to access elements from a sequence.





### String Concatenation and Replication:



&#x09;String Concatenation:

&#x09;	Joining two strings together using + operator.

&#x09;String Replication:

&#x09;	we can repeat a string multiply times using \* operator.





### Decision making statement:

Here the if statement takes a condition and make one decision if the condition is true else make another decision.



Syntax:(Rules to write a program)

if condition:

&#x09;#code

else:

&#x09;#code



\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_30/07/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_





## while loop:

&#x09;It loops over a condition and repeats the block's execution as long as the condition is true.



#### Every while loop has three major parts:

initialization

condition

increment/decrement





\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_24/08/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_







## Note:

#### &#x09;A program exits a loop only when it encounters a break statement or it completed it.

### Nested loops:

&#x09;	Defining a loop inside another loop. and python support cross nested loop.

Types of nested loops:

* For inside For loop:

&#x09;	Here one for loop in defined inside an another for loop.

* While loop inside While loop
* For loop inside While loop
* While loop inside For loop







\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_31/08/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_





#### User defined function:

##### &#x09;It is a block of code which performs a certain action when we call it.

##### &#x09;These are the function created by the developers, coders.

#### Block of code:

##### &#x09;A set of multiple lines of code/program.

#### Why Functions:

&#x09;These are used to reuse a block of code again and again



Types of functions:

Built in : These are already defined and stored in python packages.

user Define functions:

&#x09;These are the functions created by the programmers/user









\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_01/09/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



Function with parameters:



parameters:

&#x09;These are the variables passed to a function during function definition. And are passed inside the braces in the function declaration line.

Arguments:

&#x09;Arguments







Functions with return statement:

&#x09;return makes a function to give some values as output.

so that you can use that output in further calculation or to pass that output as argument to another function.





***when do  we use print statement and when to use return statement in a function?***



We use print function if we don't want to use the









Types of Arguments:

Here we will see in how many ways we can pass argument to the parameters of a function



1 Positional arguments:

&#x09;Here we are passing arguments to the parameters based on the position of parameters.

2 Default arguments:

&#x09;If we don't have any arguments during function call the function consider the default argument assigned at the function definition, if we pass an argument during function calling, the function consider the argument.



Note: we can't pass normal parameters after default parameters.



3 Keyword arguments

4 Variable length arguments

5 Variable length keyword arguments





\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_08/09/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_





### Global:

Here the variables/objects are defined out of the function and are accessible through out the program. variables with global scope are called global variables.







\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_09/09/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_





### Enclosing/nonlocal:

&#x09;Here the variable is defined in an outer function of an nested function.

&#x09;It is available in both the outer and inner function. But there are not available out of my outer function.







To edit an nonlocal/enclosing variable inside a local function, I use nonlocal variable.



Note:

When every python encounters an object/variable if first check local scope the in enclosing scope then in global scope then in built in scope. If it is not available in anywhere in these scopes the  it return an error.(LEGB order)









\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_18/09/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



## Methods:



function:

It is a block of code written to perform a certain task and it is executed when we call it.





Method is also a function but it is attached to an object.

Syntax: objectName.methodName()



String Methods:

&#x09;These are the functions which are attached to string object.



&#x09;

upper() method:

&#x09;It is used to convert all the lower case characters in a string to a upper case character.









\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_21/09/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



### Methods:

#### List methods:

append

insert

extend

remove

sort(): It is used to arrange an list of elements in ascending order.

when we pass list of strings to sort functions, it sorts them based on the ASCII value of the characters.



reverse(): It reverse the order of the elements we pass







#### Tuple methods:



count():

&#x09;It returns the number of occurrences of an element in a tuple.

Note:

&#x09;If you check the count of the element the doesn't exist in the tuple is it return 0.



Index():

&#x09;It return the index number of the element pass to it.

Note:

&#x09;It raise a valueerror when we check for the index number of the element which does not exists in the list/tuple.







### Set methods:



add(): It adds an element to a set.



Update(): It is to add multiple elements to  a set at once.



Note:

&#x09;Here we pass multiple values to update method as a sequence of values if not it considers each character as a element and add to the set

&#x09;







Subset():

set1 becomes the subset of set2 when all the elements of set1 are also available in set2.



Superset():

set2 become superset of set1 if it consists of more values then set1 and every values in the set1 need to be in the set 2.





Union():

&#x09;It combines the elements of two sets





### dictionary:

Keys():It return the list of all keys in the dictionary.

values():It return the list of all values in the dictionary.

items(): It return list of pair of tuples of key, values of a dictionary.

get(): It return the value of a key if it exists.



If we use get method to access the key which does not exists then it return none.





we can pass an optional message to get method incase what to display when the key does not exist.



copy(): creates a duplicate dictionary of existing dictionary.





clear():

&#x09;Deletes all the elements in the sequence.









\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_25/09/2026\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_





## Comprehensions:



&#x09;Comprehensions are used to generate a sequence from a existing sequence.

we write Comprehensions when logic is small and easy.

eg: num:\[1,2,3,4,5]

&#x20;   sqnum:\[1,4,9,16,25]





seq1=\[expression for item in seq if condition]



##### Type of Comprehensions:

###### list Comprehensions:\[]

###### set Comprehensions:{}

###### dict Comprehensions:{key:values}

###### tuple Comprehensions:()









Note: real time usage of Comprehensions:

To generate matrix.





###### dict Comprehensions:{key:values}:



&#x09;Used to generate dictionary from an existing seq.



{key:values for item in seq if condition}





Lambda function:





def: It is a one line function, nameless function, work without return statement, used for simple operations.





Note: 	Lambda functions allows only one single expression

&#x09;Lambda function does not required return keyword because they return output automathially

&#x09;We can't perform assiment operations inside the lambda function.





\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_05-10-26\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



Higher order functions:









def cal (sal, per):

&#x09;total=sal+(sal\*per/100)



These are the functions which task another function as argument.

map():	It maps the given function to each and every element of the

seq it taken.



syntax: map(func,seq)





filter(): just like map , it takes a function and a seq as arguments and returns only

the values from the seq which satisfies the condition given in t function it is taken.





nums=\[345,766,233,987,445,770,293,900]



write a lambda function to check whether a num is greater than 550 and

&#x20;less than 800 and pass it to filter function to filter out the numbers

which satisfies the function in a seq





\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_07-10-26\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_





Sorted():It is used to sort a sequence by using a function as a key.

Syntax: sorted(seq, key=function)



note: By default it sort the element in the ascending order



reduce(): It reduce a seq to one single value based on the function given.

note: for reduce function we can pass the default value for the first parameter as initializer.







\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_09-10-26\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

recursion:

&#x09;It is a process where a function called itself to solve the smaller version of the same problem.



Function which does recursions is called recursive function.



Every recursive function has two parts:

Base case: To tell when to stop the recursion process.



Recursive case: To call the function itself to solve the smaller version of the problem.



why recursion:

&#x09;Recursions are useful when we are dealing with complicated structures like trees, graphs etc.











Module:

&#x09;It is a python file which consists of all the function and methods which we can use in our program



Package:

&#x09;It is a folder/directory which consists of multiple modules.





Library:

&#x09;Collection of packages forms a library.







random module:

&#x09;This module is used to select are generate pseudo random objects.





what does random do:

&#x09;it either generate or select pseudo random objects.



why: Because it follows a code/algorithm to generate





operator precedence:

&#x09;when we have more than one operator in an expression, then which operation should happened first is decided according to the operator precedence.



for mathematical operators we use precedence we use as BODMAS(Bracket, order, division, Multiplication, Addition, Substraction).







#### Encapsulation:



public:

These data can be accessed out of your program and by default all the data we provided in the program are public data.



private:(\_)

These are used for name sake, to tell the user not to access the data publicly.



protected:(\_\_)

These data should not be accessed out of my program, we use \_\_ to declare a method or data as protected.





#### Inheritance:



The process of loading data and methods from parent class to child class is called inheritance.



Types of inheritance:

1. Single Inheritance:
Here one parent class has only one child class.
2. Multiple Inheritance
3. Multilevel Inheritance
4. Hierarchical Inheritance
5. Hybrid Inheritance







super():

&#x09;it is used to run the parent class methods in child class





2.Muliple Inheritance:

Here for one child class there are more then one parent class.



WAP to built smart watch by inherting watch and

fitness features from watch and fitnessTracking app classes repectively.





WAP to create flying cars by inheriting car features from car class and plane features from Plane Class.





Multi Level Inheritance:

&#x09;Here Frist class is inherited by second Class and second is inherited by third class and so on ....



WAP to perform multi level inheritance for person, employee and manager





Hierarchical Inheritance:



Here one parent class has multiple child classes.



eg:

class Emp:



WAP with a parent class vehicle class and child classes Cara and bike with common features fuel Capacities





Hybrid Inheritance:

&#x09;Using more then one type of inheritance together is called hybrid

Inheritance.





WAP to perform hierarchical an multiple Inheritance together.





\*\*\*\* WAP PERFORM HYBRID INHERITANCE WITH CLASSES person, students, Employee, PhD Student.





Most Repeated





Polymorphism: poly - many and morph -forms



&#x09;Same method behaving differently for objects of different

classes.



type(): It tells us which class is used to create the object.





Different types of polymorphism:

Method Overriding:

Changing the functionality of parent class method in child class method



Relation b/w method overriding and polymorphism:

&#x09;Using method overriding we are performing polymorphism.

WAP



Duck Typing:

&#x09;Using an object without considering which class is used to create that object is caller duck typing.



If it quacks like duck and walks like duck then it is a duck.



Operator Overloading

Magic methods





Exceptional Handling:

&#x09;Errors the mistakes happened in the program during compile time.



&#x09;Exceptions are the errors what are detected during run time.



&#x09;Exception Handling is the process of handling the run time error so that my program won't get crashed because of that error.



To handle our exception we use two keywords: try and except



syntax:

&#x09;try:

&#x09;	#code that raise logical errors

&#x09;except errorname:

&#x09;	#









File Handling:

&#x09;dealing with creation, updation and accessing of data in file through





why?

To store the calculated data











Iterators:

These are the object that return one element for each iteration

eg: for loop

anything with \_\_iter\_\_() and \_\_next\_\_() methods in it is an iterator.



when you try to access beyond the values in an iterable, you get stopiteration exception







Iterables:

&#x09;These are the objects on which we can loop/iterate.









generators are preferred to deal with infinity sequences.







Decorators:

&#x09;These are used to change the functionalities of a function without changing its code.



Multi Threading :-



Process : It is a currently running program in the system.





Thread : It performs tasks after tasks sequentially in a process.





By default every









































&#x09;

