---
id: sql-case-expression
sidebar_position: 26
title: "SQL CASE Expression"
sidebar_label: "SQL CASE"
description: "The SQL CASE expression is used to add conditional logic to SQL queries."
tags: [sql, dbms, database, case, conditional]
---

The `CASE` expression in SQL is used to apply conditional logic within a query. It allows you to return different values based on specific conditions, similar to an `if-else` statement in programming.

### Video Explanation

<LiteYouTubeEmbed
  id="Twusw__OzA8"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Intermediate SQL Tutorial | Case Statement | Use Cases"
  lazyLoad={true}
  webp
/>

### Syntax

There are two main formats for the `CASE` expression: **Simple CASE** and **Searched CASE**.

#### Simple CASE

```sql
SELECT column_name,
    CASE column_name
        WHEN value1 THEN result1
        WHEN value2 THEN result2
        ...
        ELSE default_result
    END AS alias_name
FROM table_name;
```

#### Searched CASE
```sql
SELECT column_name,
    CASE 
        WHEN condition1 THEN result1
        WHEN condition2 THEN result2
        ...
        ELSE default_result
    END AS alias_name
FROM table_name;
```

#### Worked Example and Boundary Execution

To see how the Simple `CASE` expression executes on concrete data, consider a `Products` table containing typical categories (1: Electronics, 2: Furniture, 3: Groceries), an unmatched category ID (`4`), and a boundary record with a `NULL` category:

```sql
-- Create fixture table
CREATE TABLE Products (
    ProductID INTEGER PRIMARY KEY,
    ProductName TEXT NOT NULL,
    CategoryID INTEGER
);

-- Populate fixture rows (worked categories, unmatched category, and NULL boundary)
INSERT INTO Products (ProductID, ProductName, CategoryID) VALUES
(1, 'Laptop', 1),
(2, 'Desk', 2),
(3, 'Apples', 3),
(4, 'Notebook', 4),
(5, 'Gift Card', NULL);

-- Execute Simple CASE worked example and boundary evaluation (omitting ELSE)
SELECT 
    ProductName,
    CASE CategoryID
        WHEN 1 THEN 'Electronics'
        WHEN 2 THEN 'Furniture'
        WHEN 3 THEN 'Groceries'
        ELSE 'Other'
    END AS CategoryLabel,
    CASE CategoryID
        WHEN 1 THEN 'Electronics'
        WHEN 2 THEN 'Furniture'
        WHEN 3 THEN 'Groceries'
    END AS BoundaryNoElse
FROM Products;
```

```text
ProductName  CategoryLabel  BoundaryNoElse
-----------  -------------  --------------
Laptop       Electronics    Electronics
Desk         Furniture      Furniture
Apples       Groceries      Groceries
Notebook     Other          NULL
Gift Card    Other          NULL
```

#### Step-by-Step Derivation and Intermediate States

Evaluating the query against the relation corresponds directly to a row-wise scan (similar to an array `map` operation) followed by sequential branch matching:

1. **Relation Scan (Row Iteration):**
   The SQL execution engine streams each tuple `(ProductID, ProductName, CategoryID)` from `Products`.
2. **Key Extraction & Sequential Comparison:**
   For each tuple, the scalar expression `CategoryID` is evaluated against each `WHEN` target value in lexical order:
   - **Row 1 (`'Laptop'`, `1`):** `CategoryID = 1` matches the first branch `WHEN 1`. Evaluation short-circuits, assigning `CategoryLabel = 'Electronics'`. Similarly, `BoundaryNoElse` matches and yields `'Electronics'`.
   - **Row 2 (`'Desk'`, `2`):** `CategoryID = 1` is FALSE; `CategoryID = 2` matches `WHEN 2`. Evaluation short-circuits, yielding `CategoryLabel = 'Furniture'` and `BoundaryNoElse = 'Furniture'`.
   - **Row 3 (`'Apples'`, `3`):** `CategoryID = 1` and `CategoryID = 2` are FALSE; `CategoryID = 3` matches `WHEN 3`. Evaluation yields `CategoryLabel = 'Groceries'` and `BoundaryNoElse = 'Groceries'`.
   - **Row 4 (`'Notebook'`, `4`):** `CategoryID` matches neither 1, 2, nor 3. For `CategoryLabel`, evaluation falls through to the explicit `ELSE 'Other'`. For `BoundaryNoElse`, no `ELSE` branch is specified; following the SQL standard contract, it yields `NULL`.
   - **Row 5 Boundary (`'Gift Card'`, `NULL`):** In SQL three-valued logic, comparing `NULL` to any literal (`NULL = 1`, `NULL = 2`, `NULL = 3`) evaluates to `UNKNOWN` (not `TRUE`). Consequently, no `WHEN` branch matches. `CategoryLabel` falls through to the `ELSE` branch yielding `'Other'`, while `BoundaryNoElse` defaults to `NULL`.
3. **Projection:**
   The intermediate values are projected into the final output relation with column aliases `ProductName`, `CategoryLabel`, and `BoundaryNoElse`.

### Key Points
* Simple CASE compares an expression to a list of values and returns the corresponding result.
* Searched CASE evaluates a list of conditions and returns the result for the first condition that is TRUE.
* The ELSE clause is optional. If no conditions are met and ELSE is not specified, the CASE expression will return NULL.

### Examples

**Example 1: Simple CASE**

***Assign a label based on a product’s category.***

```sql
SELECT ProductName,
    CASE CategoryID
        WHEN 1 THEN 'Electronics'
        WHEN 2 THEN 'Furniture'
        WHEN 3 THEN 'Groceries'
        ELSE 'Other'
    END AS CategoryLabel
FROM Products;
```

**Example 2: Searched CASE**

***Assign a rating based on the price of a product.***

```sql
SELECT ProductName, Price,
    CASE 
        WHEN Price > 100 THEN 'Expensive'
        WHEN Price BETWEEN 50 AND 100 THEN 'Moderate'
        WHEN Price < 50 THEN 'Affordable'
        ELSE 'Unknown'
    END AS PriceRange
FROM Products;
```

**Example 3: Using CASE with Aggregation**

***Calculate the total sales for online and in-store orders separately.***

```sql
SELECT 
    SUM(CASE WHEN OrderType = 'Online' THEN Amount ELSE 0 END) AS OnlineSales,
    SUM(CASE WHEN OrderType = 'In-Store' THEN Amount ELSE 0 END) AS InStoreSales
FROM Orders;
```

**Note :**
* CASE expressions can be used in SELECT, WHERE, ORDER BY, and GROUP BY clauses.
* CASE can simplify complex IF-THEN-ELSE logic and help make SQL queries more readable.
* In GROUP BY statements, CASE is often used with aggregate functions to conditionally group data.
