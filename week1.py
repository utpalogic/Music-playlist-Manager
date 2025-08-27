# 1) Write a program to find the sum of odd and even numbers from a given list.
# ➤ Topic: List Traversal, Conditional Logic
def sum_odd_even(num):
    odd_sum = 0
    even_sum = 0
    for n in num:
        if n % 2 == 0:
            even_sum += n
        else:
            odd_sum += n
    return odd_sum, even_sum

num = [1, 2, 3, 4, 5,6, 7, 8, 9, 10]
odd_sum, even_sum = sum_odd_even(num)
print("Sum of odd numbers:", odd_sum)
print("Sum of even numbers:", even_sum)

# 2) Write a program to find the maximum and minimum elements from a list.
#➤ Topic: Linear Search, Comparison Operations
def find_max_min(l1):
    max_num = l1[0]
    min_num = l1[0]
    for n in l1:
        if n > max_num:
            max_num = n
        if n < min_num:
            min_num = n
    return max_num, min_num
l1 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
print("Maximum number:", find_max_min(l1)[0])
print("Minimum number:", find_max_min(l1)[1])

# 3) Generate the Fibonacci sequence using a list.
#➤ Topic: Recursion (optional), Sequence Generation, List Appending
def fibo (n):
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_fib = fib_sequence[i - 1] + fib_sequence[i - 2]
        fib_sequence.append(next_fib)
    return fib_sequence[:n]
print("Fibonacci sequence:", fibo(10))

#4 ) Create a list that contains only unique elements by removing duplicates from an existing list.
#➤ Topic: Sets, List Traversal, Duplicate Removal
list1 = [1, 2, 2, 3, 4, 4, 5]
unique_list = []

for item in list1:
    if item not in unique_list:
        unique_list.append(item)

print(unique_list)

# 5) Write a program to reverse a list.
#➤ Topic: List Indexing, Slicing, or Loop-based Reversal
my_list = [1, 2, 3, 4, 5]
reversed_list = my_list[::-1]
print(reversed_list)  

# 6) Filter and display elements from a list that are divisible by both 2 and 3.
#➤ Topic: Filtering, Modulo Operations
my_list = [1, 2, 3, 4, 6, 12, 15, 18, 20, 24, 30]
filtered_list = []
for x in my_list:
    if x % 2 == 0 and x % 3 == 0:
        filtered_list.append(x)
print(filtered_list)  

# 7) Perform an alternating merge of two lists (interleave their elements).
#➤ Topic: Zipping, List Indexing
list1 = [1, 3, 5]
list2 = [2, 4, 6]

merged_list = []

for a, b in zip(list1, list2):
    merged_list.append(a)
    merged_list.append(b)

print(merged_list)  

# 8) Write a program to perform element-wise addition of two lists.
#➤ Topic: List Comprehension, Element-wise Operations
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list_sum = [a + b for a, b in zip(list1, list2)]
print("Element-wise addition:", list_sum)  

# 9) Calculate the factorial of a number using a for loop and if-else logic.
# ➤ Topic: Looping, Conditional Statements
num = int(input("Enter a number: "))

if num < 0:
    print("Negative numbers do not have a factorial")
elif num == 0 or num == 1:
    print("Factorial of", num, "is 1")
else:
    factorial = 1
    for i in range(2, num + 1):
        factorial *= i
    print("Factorial of", num, "is", factorial)

# Matrix Operations 2D arrays
# 10) Write a program to calculate the sum of diagonal elements, elements above/below the
#diagonal, row-wise and column-wise sums, and find the maximum/minimum in each column
#of a matrix.
#➤ Topic: Matrix Traversal, Conditional Index Checking, Aggregation

matrix = [
    [2, 5, 7],
    [4, 3, 8],
    [6, 1, 9]
]
rows = len(matrix)
cols = len(matrix[0])
diag_sum = 0
above_diag_sum = 0
below_diag_sum = 0

row_sums = []
col_sums = [0] * cols
col_max = [float('-inf')] * cols
col_min = [float('inf')] * cols

for i in range(rows):
    row_sum = 0
    for j in range(cols):
        val = matrix[i][j]
        row_sum += val

        # Diagonal check
        if i == j:
            diag_sum += val
        elif i < j:
            above_diag_sum += val
        elif i > j:
            below_diag_sum += val

        # Column-wise aggregation
        col_sums[j] += val
        col_max[j] = max(col_max[j], val)
        col_min[j] = min(col_min[j], val)

    row_sums.append(row_sum)

print("Matrix:")
for row in matrix:
    print(row)

print("\nSum of diagonal elements:", diag_sum)
print("Sum of elements above diagonal:", above_diag_sum)
print("Sum of elements below diagonal:", below_diag_sum)

print("\nRow-wise sums:", row_sums)
print("Column-wise sums:", col_sums)
print("Column-wise max values:", col_max)
print("Column-wise min values:", col_min)


