dic = {}

with open('day1input.txt', 'r') as file:
    for line in file:
        curr = line.strip()

        dic[curr] = dic.get(curr, 0) + 1
   
desc = {key: value for key, value in sorted(dic.items(), key=lambda item: item[1], reverse=True)}

it = iter(desc)
first = int(next(it))
second = int(next(it))
third = int(next(it))

answer = first * second * third

# print(answer)

asc = {key: value for key, value in sorted(dic.items(), key=lambda item: item[1])}

it = iter(asc)
first = int(next(it))
second = int(next(it))
third = int(next(it))

answer = first * second * third

print(answer)