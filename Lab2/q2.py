text = ''
freq_list = ['th', 'he', 'ar', 'ing', 'e', 'or']
with open('PES1UG23CS433.txt', 'r') as file:
    for i in file:
        text+=i.lower()

for i in freq_list:
    count_occurance = text.count(i)
    print(f"The number of times '{i}' occurs: {count_occurance}")