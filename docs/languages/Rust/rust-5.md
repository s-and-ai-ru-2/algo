---
id: rust-functions
title: Rust Functions
sidebar_position: 3
description: Learn about functions in Rust with examples.
---

# Rust Functions

Functions are reusable blocks of code used to perform a specific task.

Functions help make programs:

- Cleaner
- Reusable
- Easy to understand
- Easy to maintain

In Rust, the `main()` function is the starting point of every program.

## Video Explanation

<LiteYouTubeEmbed
  id="SqT5YglW3qU"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Rust Functions Are Weird (But Be Glad)"
  lazyLoad={true}
  webp
/>

---

# Basic Function Syntax

Functions are created using the `fn` keyword.

## Syntax

```rust
fn function_name() {
    // code
}
```

## Example

```rust
fn greet() {
    println!("Welcome to Rust!");
}

fn main() {
    greet();
}
```

### Output

```text
Welcome to Rust!
```

---

# Function Parameters

Functions can accept values called parameters.

Parameters are written inside parentheses.

## Example

```rust
fn greet(name: &str) {
    println!("Hello, {}", name);
}

fn main() {
    greet("Hemlata");
}
```

### Output

```text
Hello, Hemlata
```

---

# Multiple Parameters

A function can have multiple parameters.

## Example

```rust
fn add(a: i32, b: i32) {
    println!("Sum: {}", a + b);
}

fn main() {
    add(10, 20);
}
```

### Output

```text
Sum: 30
```

---

# Function Return Values

Functions can return values using the return type syntax `->`.

## Example

```rust
fn square(num: i32) -> i32 {
    num * num
}

fn main() {
    let result = square(5);

    println!("Square: {}", result);
}
```

### Output

```text
Square: 25
```

In Rust, the last expression without a semicolon is automatically returned.

---

# Using the `return` Keyword

Rust also allows returning values using the `return` keyword.

## Example

```rust
fn multiply(a: i32, b: i32) -> i32 {
    return a * b;
}

fn main() {
    let result = multiply(4, 5);

    println!("Result: {}", result);
}
```

### Output

```text
Result: 20
```

---

# Functions Without Return Value

Functions that do not return anything have a return type of `()` called the unit type.

## Example

```rust
fn message() {
    println!("This function returns nothing.");
}

fn main() {
    message();
}
```

---

# Function with Boolean Return Type

Functions can also return boolean values.

## Example

```rust
fn is_even(num: i32) -> bool {
    num % 2 == 0
}

fn main() {
    println!("{}", is_even(10));
    println!("{}", is_even(7));
}
```

### Output

```text
true
false
```

---

# Calling Functions Multiple Times

Functions can be reused multiple times in a program.

## Example

```rust
fn greet() {
    println!("Hello from Rust!");
}

fn main() {
    greet();
    greet();
    greet();
}
```

### Output

```text
Hello from Rust!
Hello from Rust!
Hello from Rust!
```

---

# Function Expressions

The last line of a function can act as an expression.

## Example

```rust
fn sum(a: i32, b: i32) -> i32 {
    a + b
}

fn main() {
    let result = sum(3, 7);

    println!("{}", result);
}
```

### Output

```text
10
```

---

# Nested Function Calls

One function can call another function.

## Example

```rust
fn display() {
    println!("Display Function");
}

fn show() {
    display();
    println!("Show Function");
}

fn main() {
    show();
}
```

### Output

```text
Display Function
Show Function
```

---

# Function Ownership Example

Rust follows ownership rules even in functions.

## Example

```rust
fn print_text(text: String) {
    println!("{}", text);
}

fn main() {
    let message = String::from("Rust");

    print_text(message);
}
```

After passing `message`, ownership moves to the function.

---

# Mutable Parameters Example

Functions can work with mutable values.

## Example

```rust
fn main() {
    let mut number = 10;

    increase(&mut number);

    println!("{}", number);
}

fn increase(num: &mut i32) {
    *num += 1;
}
```

### Output

```text
11
```

## Invariant: repeated mutable increments

The example above changes `number` once. To make an invariant meaningful, the program below repeats the same kind of mutable update and tracks how many calls have completed. `increase_checked` takes an exclusive `&mut i32` borrow and returns `Ok(())` after incrementing, or `Err` without changing the value if it is already `i32::MAX`. `increment_n` returns the final value or an overflow error.

The loop invariant is **at the start of each loop iteration, `value == start + completed`**. Before the first iteration, `value` equals `start` and `completed` is zero, so it holds. One complete iteration increments both `value` and `completed`, preserving the relation for the next loop head. When the loop ends, `completed == calls`; the same relation then gives the function's postcondition, `value == start + calls`.

The checked addition before the loop is a precondition check: if the requested final value cannot fit in `i32`, the function returns `Err` before starting. The `assert_eq!` calls are runtime checks of the invariant; they are not the invariant itself. If a future edit changes one value without updating the other, an assertion fails instead of silently returning a result that contradicts the loop state.

```rust
fn increase_checked(num: &mut i32) -> Result<(), &'static str> {
    let next = (*num).checked_add(1).ok_or("i32 overflow")?;
    *num = next;
    Ok(())
}

fn increment_n(start: i32, calls: u8) -> Result<i32, &'static str> {
    let expected_final = start
        .checked_add(i32::from(calls))
        .ok_or("i32 overflow")?;
    let mut value = start;
    let mut completed = 0_u8;

    while completed < calls {
        assert_eq!(value, start + i32::from(completed));
        increase_checked(&mut value)?;
        completed += 1;
        assert_eq!(value, start + i32::from(completed));
    }

    assert_eq!(value, expected_final);
    Ok(value)
}

fn main() {
    let mut original_number = 10;
    increase_checked(&mut original_number).expect("10 can be incremented");
    println!("Original example: {}", original_number);

    // Boundary: zero calls leave the starting value unchanged.
    assert_eq!(increment_n(10, 0), Ok(10));
    println!("Boundary (start=10, calls=0): {:?}", increment_n(10, 0));

    let variations = [
        ("start=0, calls=1", 0, 1, 1),
        ("start=-3, calls=2", -3, 2, -1),
        ("start=5, calls=5", 5, 5, 10),
        ("start=100, calls=0", 100, 0, 100),
        ("start=i32::MIN, calls=1", i32::MIN, 1, i32::MIN + 1),
        ("start=i32::MAX-2, calls=2", i32::MAX - 2, 2, i32::MAX),
    ];
    for (label, start, calls, expected) in variations {
        let actual = increment_n(start, calls);
        assert_eq!(actual, Ok(expected));
        println!("Variation ({}): {:?}", label, actual);
    }

    let overflow = increment_n(i32::MAX, 1);
    assert_eq!(overflow, Err("i32 overflow"));
    let mut maximum = i32::MAX;
    let direct_overflow = increase_checked(&mut maximum);
    assert_eq!(direct_overflow, Err("i32 overflow"));
    assert_eq!(maximum, i32::MAX);
    println!("Overflow (start=i32::MAX, calls=1): {:?}", overflow);
    println!("Checked increment at i32::MAX: {:?}; value={}", direct_overflow, maximum);
}
```

Expected output:

```text
Original example: 11
Boundary (start=10, calls=0): Ok(10)
Variation (start=0, calls=1): Ok(1)
Variation (start=-3, calls=2): Ok(-1)
Variation (start=5, calls=5): Ok(10)
Variation (start=100, calls=0): Ok(100)
Variation (start=i32::MIN, calls=1): Ok(-2147483647)
Variation (start=i32::MAX-2, calls=2): Ok(2147483647)
Overflow (start=i32::MAX, calls=1): Err("i32 overflow")
Checked increment at i32::MAX: Err("i32 overflow"); value=2147483647
```

The boundary case has zero calls, so the loop is skipped and `Ok(10)` is returned. The bounded variations check negative, zero, and near-limit values while keeping valid increments within the `i32` range. The explicit `i32::MAX` tests demonstrate the checked error path and confirm that a failed direct increment leaves the value unchanged.

---

# Advantages of Functions

Functions provide many benefits:

- Code reusability
- Better readability
- Easier debugging
- Organized programs
- Reduced code duplication

---

# Summary

Functions are one of the most important parts of Rust programming.

## Important Points

- Functions are declared using `fn`
- Parameters allow passing values
- Functions can return values
- Rust supports expression-based returns
- Functions improve code organization and reusability

Functions help developers write clean, modular, and efficient Rust programs.