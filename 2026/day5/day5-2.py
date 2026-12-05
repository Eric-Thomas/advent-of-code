import math
import sys

sys.setrecursionlimit(9999)

def dfs(num, res, buttons):
    for button in buttons:
        button = button.replace("[", "").replace("]", "")
        new_num = num

        if len(button) == 1:
            if num == 0:
                new_num = int(button)
            else:
                new_num *=10
                new_num += int(button)

        elif button[0] == "*":
            new_num *= int(button[1])

        elif button[0] == "/":
            new_num = math.floor(new_num / int(button[1]))

        elif "->" in button:
            a = button[0]
            b = button[-1]
            new_num = str(new_num)
            new_num = int(new_num.replace(a, b))

        elif "oct" in button:
            new_num = int(f"{new_num:o}")

        elif "bksp" in button:
            if len(str(new_num)) == 1:
                new_num = 0
            else:
                new_num = int(str(new_num)[:-1])

        if new_num <= 9999 and new_num not in res:
            res.add(new_num)
            dfs(new_num, res, buttons)
    

with open("inputs/day5-data.txt", "r") as fp:
    buttons = fp.readline().strip().split()
    result = set()
    dfs(0, result, buttons)

print(sum(result))