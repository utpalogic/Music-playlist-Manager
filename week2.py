#1 Write a recursive function to find the maximum value in a list:that may contain negative  number:

list1: list[int]=[-5,-20,-3,-15,-1]
def find_max(lst):
    if len(lst) == 1:
        return lst[0]
    max_of_rest = find_max(lst[1:])
    return max_of_rest if max_of_rest > lst[0] else lst[0]
print(find_max(list1))

#2 Write a recursive function to find minimum value in the list but ignore zeros wheb comparing
def recursive_min(arr):
    if len(arr)==1:
        return arr[0] if arr[0] != 0 else float('inf')
    a= arr[0] if arr[0] != 0 else float('inf')
    rest_min = recursive_min(arr[1:])
    return a if a<rest_min else rest_min
arr = [0, 3, 5, 0, 2, 1]
print(recursive_min(arr))

#3 Recursively reverse the list without using indices your function should take only the list and return a new reversed list (do not modify in-place):
corr=[10, 20, 30, 40]
def reverse_list(lst):
    if len(lst) == 0:
        return []
    return [lst[-1]] + reverse_list(lst[:-1])
print(reverse_list(corr))

# 4 Write a recursive function to check if a sentence is a palindrome ignoring spaces and case:
#"A man a plan a canal Panama"
def is_palindrome(s):
    if len(s) <= 1:
        return True
    s = s.replace(" ", "").lower()
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])
print(is_palindrome("A man a plan a canal Panama"))

#5 Combines challenge, Write a recursive function that returns both minimum and maximum values from a list:
def find_min_max(lst):
    if len(lst) == 1:
        return lst[0], lst[0]

    min_of_rest, max_of_rest = find_min_max(lst[1:])  

    return (
        min(lst[0], min_of_rest),  
        max(lst[0], max_of_rest)
    )
list2=[8,2,15,1,9,7]
min_val, max_val = find_min_max(list2)
print(f"Minimum: {min_val}, Maximum: {max_val}")