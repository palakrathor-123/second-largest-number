my_list = [12, 35, 1, 10, 34, 35]
# For unique second largest number:
unique_list = sorted(list(set(my_list)))
second_largest_unique = unique_list[-2]
print(f"The second largest unique number is: {second_largest_unique}") # Output: 34

# If duplicates of the largest number can be the 'second largest':
# e.g., in [10, 10, 7], the second largest would be 10.
sorted_list = sorted(my_list)
second_largest = sorted_list[-2]
print(f"The second largest number (allowing duplicates) is: {second_largest}") 