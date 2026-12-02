width = int(input())
height = int(input())

for row in range(height):
    if row == 0 or row == height - 1 or width == 1:
        print("*" * width)
    else:
        print("*" + " " * (width - 2) + "*")
