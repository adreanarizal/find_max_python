data = [10, 5, 30, 40, 2, 4, 9, 80, 44, 23, 3]

def find_max(data):
    biggest = data[0]

    for i in data:
        if i > biggest:
            biggest = i

    return biggest

print(find_max(data))
print(max(data))
