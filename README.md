# Pandas – Series rank() Method

## 1. Introduction

The `rank()` method in Pandas is used to assign ranks to values in a Series or DataFrame.

It helps us determine the position of each value based on its size.

For example, if we have the following values:

```python
data = [35, 85, 90, 95, 95, 75, 65]
```

The `rank()` method assigns ranks based on ascending or descending order.

Pandas provides different ranking methods to handle duplicate values.

### Importing Pandas

```python
import pandas as pd
```

---

# 2. Creating a Series

A Pandas Series is a one-dimensional labelled data structure.

### Code

```python
import pandas as pd

e = pd.Series([55, 89, 12, 5, 3, 90])

print(e)
```

### Output

```text
0    55
1    89
2    12
3     5
4     3
5    90
dtype: int64
```

### Explanation

- `pd.Series()` converts a list into a Pandas Series.
- Each value gets an index starting from 0.
- `e` stores the created Series.

---

# 3. rank() Method

## Definition

The `rank()` method assigns a numerical rank to every value in a Series or DataFrame.

By default:
- Ranking is performed in ascending order.
- The smallest value receives rank 1.
- The largest value receives the highest rank.
- Duplicate values receive the average of their possible ranks.

### Syntax

```python
Series.rank(
    axis=0,
    method="average",
    numeric_only=False,
    na_option="keep",
    ascending=True,
    pct=False
)
```

### Important Parameters

| Parameter | Description |
|---|---|
| axis | Specifies the ranking axis for a DataFrame |
| method | Defines how duplicate values should be ranked |
| numeric_only | Considers only numerical columns when applicable |
| na_option | Defines how missing values should be ranked |
| ascending | Determines ascending or descending order |
| pct | Returns ranks as percentage values |

---

# 4. Ranking in Ascending Order

## Definition

Ascending ranking means arranging values from smallest to largest.

- Smallest value receives rank 1.
- Largest value receives the highest rank.

### Example

```python
import pandas as pd

x = [3, 89, 45, 45, 45, 99, 99, 101]

x = pd.Series(x)

print(x)

y = x.rank(ascending=True)

print(y)
```

### Output

```text
0      3
1     89
2     45
3     45
4     45
5     99
6     99
7    101
dtype: int64

0    1.0
1    5.0
2    3.0
3    3.0
4    3.0
5    6.5
6    6.5
7    8.0
dtype: float64
```

### Explanation

The values are ranked in ascending order.

| Value | Rank |
|---|---:|
| 3 | 1 |
| 45 | 3 |
| 45 | 3 |
| 45 | 3 |
| 89 | 5 |
| 99 | 6.5 |
| 99 | 6.5 |
| 101 | 8 |

**Why does 45 receive rank 3?**

There are three occurrences of 45.

Their possible ranks are 2, 3, and 4.

Pandas calculates their average:

(2 + 3 + 4) / 3 = 3

Therefore, all three occurrences receive rank 3.

**Why does 99 receive rank 6.5?**

The two occurrences of 99 would receive ranks 6 and 7.

Their average is:

(6 + 7) / 2 = 6.5

Therefore, both receive rank 6.5.

---

# 5. Ranking in Descending Order

## Definition

Descending ranking means arranging values from largest to smallest.

- Largest value receives rank 1.
- Smallest value receives the highest rank.

### Example

```python
y = x.rank(ascending=False)

print(y)
```

### Output

```text
0    8.0
1    3.0
2    6.0
3    6.0
4    6.0
5    2.5
6    2.5
7    1.0
dtype: float64
```

### Explanation

The largest value receives rank 1.

| Value | Rank |
|---|---:|
| 101 | 1 |
| 99 | 2.5 |
| 99 | 2.5 |
| 89 | 4 |
| 45 | 6 |
| 45 | 6 |
| 45 | 6 |
| 3 | 8 |

The default ranking method is `average`.

Therefore, duplicate values receive the average of their possible ranks.

---

# 6. Different Ranking Methods

Pandas provides five main methods to handle duplicate values.

1. average
2. min
3. max
4. first
5. dense

Let's understand each method.

## 6.1 method="average"

### Definition

The `average` method assigns the average rank to duplicate values.

It is the default ranking method in Pandas.

### Syntax

```python
Series.rank(method="average")
```

### Example

```python
x = pd.Series([3, 89, 45, 45, 45, 99, 99, 101])

y = x.rank(method="average")

print(y)
```

### Output

```text
0    1.0
1    5.0
2    3.0
3    3.0
4    3.0
5    6.5
6    6.5
7    8.0
dtype: float64
```

### Explanation

- 3 receives rank 1.
- The three occurrences of 45 receive average rank 3.
- 89 receives rank 5.
- The two occurrences of 99 receive average rank 6.5.
- 101 receives rank 8.

**Important:** Duplicate values receive the average of their possible ranks.

---

## 6.2 method="min"

### Definition

The `min` method assigns the smallest possible rank to all duplicate values.

### Syntax

```python
Series.rank(method="min")
```

### Example

```python
y = x.rank(method="min")

print(y)
```

### Output

```text
0    1.0
1    5.0
2    2.0
3    2.0
4    2.0
5    6.0
6    6.0
7    8.0
dtype: float64
```

### Explanation

Consider the value 45.

It appears three times and occupies positions 2, 3, and 4.

The `min` method assigns the smallest rank to all three occurrences.

Therefore:

| Value | Rank |
|---|---:|
| 45 | 2 |
| 45 | 2 |
| 45 | 2 |

Similarly, both occurrences of 99 receive rank 6.

**Important:** The next rank is skipped after duplicate values.

---

## 6.3 method="max"

### Definition

The `max` method assigns the largest possible rank to all duplicate values.

### Syntax

```python
Series.rank(method="max")
```

### Example

```python
y = x.rank(method="max")

print(y)
```

### Output

```text
0    1.0
1    5.0
2    4.0
3    4.0
4    4.0
5    7.0
6    7.0
7    8.0
dtype: float64
```

### Explanation

Consider the value 45.

It appears three times and occupies positions 2, 3, and 4.

The `max` method assigns the largest rank to all three occurrences.

Therefore:

| Value | Rank |
|---|---:|
| 45 | 4 |
| 45 | 4 |
| 45 | 4 |

Similarly, both occurrences of 99 receive rank 7.

**Important:** The largest possible rank is assigned to every duplicate value.

---

## 6.4 method="first"

### Definition

The `first` method assigns ranks based on the order in which values appear in the original Series.

If duplicate values exist, the value appearing first receives the better rank.

### Syntax

```python
Series.rank(method="first")
```

### Example

```python
data = [35, 85, 90, 95, 95, 75, 65]

x = pd.Series(data)

y = x.rank(method="first")

print(y)
```

### Output

```text
0    1.0
1    5.0
2    6.0
3    7.0
4    8.0
5    4.0
6    3.0
dtype: float64
```

### Explanation

The two occurrences of 95 receive different ranks.

| Original Index | Value | Rank |
|---|---:|---:|
| 3 | 95 | 7 |
| 4 | 95 | 8 |

The first occurrence receives rank 7, and the second occurrence receives rank 8.

**Important:** The original order is considered when assigning ranks to duplicate values.

---

## 6.5 method="dense"

### Definition

The `dense` method assigns the same rank to duplicate values without skipping the next rank.

Unlike `min` and `max`, it does not leave gaps between ranks.

### Syntax

```python
Series.rank(method="dense")
```

### Example

```python
y = x.rank(method="dense")

print(y)
```

Using:

```python
x = pd.Series([3, 89, 45, 45, 45, 99, 99, 101])
```

### Output

```text
0    1.0
1    4.0
2    2.0
3    2.0
4    2.0
5    3.0
6    3.0
7    5.0
dtype: float64
```

### Explanation

The unique values in ascending order are:

```text
3, 45, 89, 99, 101
```

Ranks are assigned as follows:

| Value | Rank |
|---|---:|
| 3 | 1 |
| 45 | 2 |
| 45 | 2 |
| 45 | 2 |
| 89 | 3 |
| 99 | 4 |
| 99 | 4 |
| 101 | 5 |

**Important:** Duplicate values receive the same rank, and the next rank is not skipped.

---

# 7. Comparison of All Ranking Methods

Let's compare all five ranking methods using the same dataset.

### Dataset

```python
data = [35, 85, 90, 95, 95, 75, 65]

x = pd.Series(data)
```

### Code

```python
print(x.rank(method="average"))
print(x.rank(method="min"))
print(x.rank(method="max"))
print(x.rank(method="first"))
print(x.rank(method="dense"))
```

### Comparison Table

| Value | Average | Min | Max | First | Dense |
|---|---:|---:|---:|---:|---:|
| 35 | 1 | 1 | 1 | 1 | 1 |
| 85 | 4 | 4 | 4 | 4 | 4 |
| 90 | 5 | 5 | 5 | 5 | 5 |
| 95 | 6.5 | 6 | 7 | 6 | 6 |
| 95 | 6.5 | 6 | 7 | 7 | 6 |
| 75 | 3 | 3 | 3 | 3 | 3 |
| 65 | 2 | 2 | 2 | 2 | 2 |

### Main Differences

| Method | How duplicates are ranked |
|---|---|
| average | Average of possible ranks |
| min | Smallest possible rank |
| max | Largest possible rank |
| first | Based on original order |
| dense | Same rank without skipping the next rank |

---

# 8. Additional rank() Parameters

Apart from the `method` parameter, Pandas provides other useful ranking parameters.

## 8.1 ascending

Controls the direction of ranking.

```python
x.rank(ascending=True)
```

Smallest value receives rank 1.

```python
x.rank(ascending=False)
```

Largest value receives rank 1.

## 8.2 pct

Returns ranks in percentage form instead of normal numerical ranks.

### Example

```python
print(x.rank(pct=True))
```

If a value receives rank 4 out of 7 observations, its percentage rank is:

4 / 7 = 0.5714

The output is expressed as a decimal between 0 and 1.

## 8.3 na_option

Controls how missing values are ranked.

Three available options:

| Option | Description |
|---|---|
| keep | Missing values remain NaN |
| top | Missing values receive the lowest ranks |
| bottom | Missing values receive the highest ranks |

### Example

```python
data = [35, 85, None, 95, 65]

x = pd.Series(data)

print(x.rank(na_option="keep"))
print(x.rank(na_option="top"))
print(x.rank(na_option="bottom"))
```

---

# 9. Complete List of Functions and Parameters

| No. | Function / Parameter | Description |
|---|---|---|
| 1 | `pd.Series()` | Creates a Pandas Series |
| 2 | `rank()` | Assigns ranks to values |
| 3 | `ascending=True` | Ranks from smallest to largest |
| 4 | `ascending=False` | Ranks from largest to smallest |
| 5 | `method="average"` | Assigns average ranks to duplicates |
| 6 | `method="min"` | Assigns minimum ranks to duplicates |
| 7 | `method="max"` | Assigns maximum ranks to duplicates |
| 8 | `method="first"` | Ranks duplicates according to original order |
| 9 | `method="dense"` | Ranks duplicates without gaps |
| 10 | `pct=True` | Returns percentage ranks |
| 11 | `na_option="keep"` | Keeps missing values as NaN |
| 12 | `na_option="top"` | Places missing values at the top |
| 13 | `na_option="bottom"` | Places missing values at the bottom |

---

# 10. Real-World Applications of rank()

The `rank()` method is useful in different data analysis tasks.

### 1. Employee Salary Ranking

Rank employees based on their salaries.

```python
df["Salary_Rank"] = df["SAL"].rank(
    ascending=False,
    method="dense"
)
```

The highest salary receives rank 1.

### 2. Student Marks Ranking

Rank students according to their marks.

```python
df["Rank"] = df["Marks"].rank(
    ascending=False,
    method="min"
)
```

The student with the highest marks receives rank 1.

### 3. Sales Performance Ranking

Rank sales representatives according to their total sales.

```python
df["Sales_Rank"] = df["Total_Sales"].rank(
    ascending=False,
    method="dense"
)
```

### 4. Product Ranking

Rank products based on their ratings.

```python
df["Product_Rank"] = df["Rating"].rank(
    ascending=False,
    method="average"
)
```

---

# 11. Conclusion

In this practice, we learned how to use the Pandas `rank()` method.

Topics covered:

- Creating a Pandas Series.
- Assigning ranks using `rank()`.
- Ascending and descending ranking.
- Handling duplicate values.
- Understanding all five ranking methods.
- Using percentage ranking.
- Handling missing values during ranking.
- Applying ranking in real-world data analysis.

**Key Takeaway:**

The most important concept is understanding how the five ranking methods handle duplicate values:

- `average`: Average rank.
- `min`: Lowest rank.
- `max`: Highest rank.
- `first`: Original order.
- `dense`: No gaps between ranks.

These concepts are useful when analysing employee salaries, student marks, sales performance, and other datasets.
