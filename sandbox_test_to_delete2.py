def find_largest(numbers):
    # Initialize with the first number in the array
    largest_num = numbers[0]
    
    # Iterate through the list to find the maximum value
    for num_check in numbers:
        if num_check > largest_num:
            largest_num = num_check
            
    return largest_num

# Test the function
print(find_largest([7, 17, 13, 19, 5]))

print(find_largest([1000, 50, 500]))

