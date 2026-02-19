# 📘 Python Notes – Lists & Tuples

Beginner-friendly notes covering:
- Lists in Python
- List Methods
- List Slicing
- Mutable vs Immutable
- Tuple Basics
- Practice Programs

---

# 🔹 1️⃣ Lists in Python

## 📌 What is a List?

A **list** is a collection of multiple values stored in a single variable.

```python
marks = [60.4, 78.9, 89.1, 67.9, 45.4]
```

### ✅ Features of Lists
- Ordered
- Mutable
- Allow duplicate values
- Indexed (starts from 0)

---

## 📌 Indexing

```python
marks = [60, 70, 80, 90]

print(marks[0])  # 60
print(marks[3])  # 90
```

### 🔹 Negative Indexing

```python
print(marks[-1])  # 90
print(marks[-2])  # 80
```

---

## 📌 List Slicing

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[0:3])   # [10, 20, 30]
print(numbers[:3])    # [10, 20, 30]
print(numbers[2:])    # [30, 40, 50]
print(numbers[-3:])   # [30, 40, 50]
```

---

# 🔹 2️⃣ List Methods

## 📌 append()

Adds element at the end of the list.

```python
numbers = [1, 2, 3]
numbers.append(4)
print(numbers)
```

---

## 📌 sort()

Sorts list in ascending order.

```python
numbers = [3, 1, 2]
numbers.sort()
print(numbers)
```

### 🔹 Descending Order

```python
numbers.sort(reverse=True)
```

---

## 📌 reverse()

Reverses the order of elements.

```python
numbers.reverse()
```

---

## 📌 insert()

Inserts element at specific index.

```python
numbers.insert(1, 10)
```

---

## 📌 remove()

Removes specific value.

```python
numbers.remove(10)
```

---

## 📌 pop()

Removes element using index.

```python
numbers.pop(2)
```

---

## 📌 count()

Counts how many times a value appears.

```python
grades = ["A", "B", "A", "C", "A"]
print(grades.count("A"))
```

---

# 🔹 3️⃣ Mutable vs Immutable

- Lists → Mutable (can be changed)
- Strings → Immutable
- Tuples → Immutable

```python
student = ["Santosh", 90]
student[0] = "Karan"   # ✅ Allowed
```

---

# 🔹 4️⃣ Tuples in Python

## 📌 What is a Tuple?

A **tuple** is similar to a list but it is immutable.

```python
student = ("Santosh", 89.8, "Karnataka")
```

### ✅ Features of Tuple
- Ordered
- Immutable
- Indexed
- Allows duplicate values

---

# 🔹 5️⃣ Practice Programs

## 1️⃣ Store 3 Favorite Movies

```python
movies = []

movies.append(input("Enter first movie: "))
movies.append(input("Enter second movie: "))
movies.append(input("Enter third movie: "))

print(movies)
```

---

## 2️⃣ Palindrome Check in List

```python
list1 = [1, 2, 3, 2, 1]

copy_list = list1.copy()
copy_list.reverse()

if copy_list == list1:
    print("Palindrome")
else:
    print("Not Palindrome")
```

---

## 3️⃣ Sort Grades from A to D

```python
grades = ["C", "D", "A", "A", "B", "B", "A"]

grades.sort()
print(grades)
```

---

# 🔥 Important Points

- `.sort()` modifies original list and returns `None`
- Use `sorted()` if you want a new sorted list
- Lists are mutable
- Tuples are immutable
- Index starts from 0

---

# 🚀 Author

Santosh Pujari  
CSE Student | Python Learner | Future Software Engineer 💻🔥
