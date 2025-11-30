# Functions Information

Functions are reusable blocks of code that perform a specific task. They help organize code, make it more readable, and avoid repetition.

## Creating Functions

The way you create functions varies depending on the programming language. Here are some examples:

**JavaScript:**

```javascript
// Function declaration
function myFunction(parameter1, parameter2) {
  // Function body
  return someValue;
}

// Function expression
const myFunc = function(parameter1, parameter2) {
  // Function body
  return someValue;
};

// Arrow function (ES6)
const myArrowFunc = (parameter1, parameter2) => {
  // Function body
  return someValue;
};
```

**Python:**

```python
def my_function(parameter1, parameter2):
  # Function body
  return some_value
```

**Java:**

```java
public static int myFunction(int parameter1, int parameter2) {
  // Function body
  return someValue;
}
```

## Function Parameters

Functions can accept parameters as input. Parameters are variables that receive values when the function is called.

*   Parameters are defined within the parentheses `()` in the function definition.
*   You can specify the data type of parameters in some languages (e.g., Java).
*   Functions can have zero or more parameters.

### Positional Parameters

Positional parameters are passed to the function in the order they are defined.

**JavaScript:**

```javascript
function greet(firstName, lastName) {
  return `Hello, ${firstName} ${lastName}!`;
}

console.log(greet("John", "Doe")); // Output: Hello, John Doe!
```

### Keyword Parameters

Keyword parameters (also known as named parameters) are passed to the function with the parameter name explicitly specified. This is common in Python.

**Python:**

```python
def greet(firstName, lastName):
  return f"Hello, {firstName} {lastName}!"

print(greet(firstName="John", lastName="Doe")) # Output: Hello, John Doe!
```

### Default Parameter Values

You can specify default values for parameters. If a value is not provided for a parameter with a default value, the default value is used.

**JavaScript:**

```javascript
function greet(name = "Guest") {
  return `Hello, ${name}!`;
}

console.log(greet()); // Output: Hello, Guest!
console.log(greet("John")); // Output: Hello, John!
```

**Python:**

```python
def greet(name="Guest"):
  return f"Hello, {name}!"

print(greet()) # Output: Hello, Guest!
print(greet("John")) # Output: Hello, John!
```

### Rest Parameters

Rest parameters allow you to pass an indefinite number of arguments to a function as an array.

**JavaScript:**

```javascript
function sum(...numbers) {
  let total = 0;
  for (let number of numbers) {
    total += number;
  }
  return total;
}

console.log(sum(1, 2, 3, 4)); // Output: 10
```

## Return Values

Functions can return a value as output. The `return` statement is used to specify the value that the function returns.

*   If a function doesn't have a `return` statement, it may return `null` or `undefined` (depending on the language).
*   The data type of the return value can be specified in some languages (e.g., Java).

### Returning Multiple Values

In some languages like Python, you can return multiple values from a function as a tuple.

**Python:**

```python
def get_name():
  return "John", "Doe"

firstName, lastName = get_name()
print(firstName, lastName) # Output: John Doe
```

### Returning Objects/Arrays

Functions can also return objects or arrays.

**JavaScript:**

```javascript
function createPerson(firstName, lastName) {
  return {
    firstName: firstName,
    lastName: lastName
  };
}

const person = createPerson("John", "Doe");
console.log(person.firstName, person.lastName); // Output: John Doe
```

## Function Scope

The scope of a variable refers to the region of the code where the variable is accessible.

*   Variables declared inside a function have local scope, meaning they are only accessible within the function.
*   Variables declared outside a function have global scope, meaning they are accessible from anywhere in the code.

### Local Scope

```javascript
function myFunction() {
  let x = 10; // x is only accessible within myFunction
  console.log(x);
}

myFunction(); // Output: 10
// console.log(x); // Error: x is not defined
```

### Global Scope

```javascript
let x = 10; // x is accessible from anywhere

function myFunction() {
  console.log(x);
}

myFunction(); // Output: 10
console.log(x); // Output: 10
```

### Closure

A closure is a function that has access to the variables in its outer (enclosing) function's scope, even after the outer function has returned.

**JavaScript:**

```javascript
function outerFunction() {
  let x = 10;
  function innerFunction() {
    console.log(x); // innerFunction has access to x
  }
  return innerFunction;
}

const myFunc = outerFunction();
myFunc(); // Output: 10
```

## Advanced Concepts

### Recursion

Recursion is a technique where a function calls itself.

**JavaScript:**

```javascript
function factorial(n) {
  if (n === 0) {
    return 1;
  } else {
    return n * factorial(n - 1);
  }
}

console.log(factorial(5)); // Output: 120
```

### Higher-Order Functions

Higher-order functions are functions that can take other functions as arguments or return functions as values.

**JavaScript:**

```javascript
function operate(num1, num2, operation) {
  return operation(num1, num2);
}

function add(num1, num2) {
  return num1 + num2;
}

console.log(operate(1, 2, add)); // Output: 3
```

### Anonymous Functions

Anonymous functions are functions that don't have a name. They are often used as arguments to higher-order functions or as function expressions.

**JavaScript:**

```javascript
const numbers = [1, 2, 3];
const doubled = numbers.map(function(number) {
  return number * 2;
});

console.log(doubled); // Output: [2, 4, 6]
```

### Arrow Functions

Arrow functions are a concise way to write anonymous functions in JavaScript (ES6).

**JavaScript:**

```javascript
const numbers = [1, 2, 3];
const doubled = numbers.map(number => number * 2);

console.log(doubled); // Output: [2, 4, 6]
 function getMessage(name){
  document.write{"Hello""<br>"+name};
}
getMessage("sakshi");

const Multiply = function(a, b) {
  return a * b
};
document.write(multiply(2,4))
const square = (x) => x * x;
document.write("5")

function greet(name = "User") {
  document.write{"Hello " +name + "<br>"} ;

}
greet();
function add(a,b) {
  return a+b;
}
let sum=add(5,3);
document.write(sum);

function isEven(number) {
  if (number % 2 === 0)
   return true;
  else:
  return false;

}
document.write(isEven(4));
document.write(isEven(7));
function check(age) {
  if (age < 18 ) {
  document.write("not allowed");
  return;
  }
  document.write("Welcome!")
}
check(13);


