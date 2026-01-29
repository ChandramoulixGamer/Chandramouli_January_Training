def remove_even(numbers): #funtion to remove all evens
    return [n 
            for n in numbers 
            if n % 2 != 0] 

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(remove_even(nums))
