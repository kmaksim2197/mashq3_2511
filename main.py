words = eval(input())

max1 = ""
max2 = ""

for w in words:
    if len(w) > len(max1):
        max2 = max1
        max1 = w
    elif len(w) > len(max2) and w != max1:
        max2 = w

print("1-chi eng uzun so'z:", max1)
print("2-chi eng uzun so'z:", max2)
