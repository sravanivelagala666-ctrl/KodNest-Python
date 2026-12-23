word = input()
first = int(input())
second = int(input())
third = int(input())

numbers = [first, second, third]
record = (first, second, third)

sliced_word = word[1:-1]
sliced_list = numbers[0:2]
reversed_tuple = record[::-1]

print(f"Middle: {sliced_word}")
print(f"First Two: {sliced_list}")
print(f"Reversed Tuple: {reversed_tuple}")
