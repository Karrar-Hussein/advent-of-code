location_list = ""
left_list = []
right_list = []

total_distance = 0
similarity_score = 0

with open("input.txt", "r") as file:
    location_list = file.read().split("\n")


for item in location_list:
    item = item.split()
    left_list.append(int(item[0]))
    right_list.append(int(item[1]))


left_list.sort()
right_list.sort()

for i in range(len(left_list)):
    total_distance += abs(left_list[i] - right_list[i])
    similarity_score += left_list[i] * right_list.count(left_list[i])


print(total_distance)
print(similarity_score)
