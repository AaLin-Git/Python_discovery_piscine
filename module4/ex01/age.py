#!/bin/bash python3
age = int(input("Please tell me your age: "))
print(f"You are currently {age} years old.")
i = 1
while (i <= 3):
	num = i * 10
	res = age + num
	print(f"In {num} years, you'll be {res} years old.")
	i += 1