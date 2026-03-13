#!/bin/bash python3

def famous_births(dict):
	sort_dict = sorted(dict, key=lambda x: (dict[x]["date_of_birth"]))
	for i in sort_dict:
		print(f"{dict[i]['name']} is a great scientist born in {dict[i]['date_of_birth']}")

women_scientists = {
	"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
	"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
	"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
	"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}

famous_births(women_scientists)
