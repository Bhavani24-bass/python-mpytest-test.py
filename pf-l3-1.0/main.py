def fizzbuzz(n):
    """
    Generates the FizzBuzz sequence up to n numbers.
    
    Returns a string with numbers/words separated by single spaces.
    """
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    
    return " ".join(result)

# Generate and print the first 1000 numbers of the FizzBuzz sequence
fizzbuzz_sequence_1000 = fizzbuzz(1000)
print(fizzbuzz_sequence_1000)
