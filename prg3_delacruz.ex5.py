text = "Riza Jane R. Dela Cruz"

length = len(text)

print("The length of the string is:", length)

print()

text = "BSIT - 1V"

count = 0
for char in text:
    count += 1

print("Total number of characters:", count)

print()

text = "Love"

first_char = text[0]

new_string = first_char + text[1:].replace(first_char, '$')

print("Modified string:", new_string)

print()

str1 = "Riza"
str2 = "Dela Cruz"

new_str1 = str2[:2] + str1[2:]
new_str2 = str1[:2] + str2[2:]

print("Result:", new_str1 + " " + new_str2)

print()

a = "THANK"
b = "YOU"
c = "VERY"
d = "MUCH"

result = a + " " + b + " " + c + " " + d

print(result)

print()

first_str = "Riza Jane"
second_str = "Dela Cruz"

result = first_str + " " + second_str

print("Concatenated string:", result)

print()

name = "Riza Jane R. Dela Cruz"
age = "19"

paragraph = ("My name is " + name + 
             " and I am " + age + 
             " years old. I am currently studying programming "
             "and learning Python.")

print(paragraph)



