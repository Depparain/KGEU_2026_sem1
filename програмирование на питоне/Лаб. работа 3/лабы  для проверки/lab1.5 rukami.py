s = input("Введите строку: ").strip()
temp = s
if temp.startswith(("+", "-")):
    temp = temp[1:]
if temp.isdigit():
    print(1)
elif temp.count(".") == 1:
    left, right = temp.split(".")
    if (left.isdigit() or left == "") and (right.isdigit() or right == "") and (left or right):
        print(2)
    else:
        print(0)
else:
    print(0)