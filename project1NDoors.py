print("Enter the number of doors:")
n = int(input()) #numOfDoors
doors = [False] * n
for i in range(n): #numOfPasses
    pass_num = i + 1  #convert to 1-based pass number
    for j in range(pass_num - 1, n, pass_num):
        doors[j] = not doors[j]
        print(
            f"i: {pass_num}; j:{j + 1}; step size: {pass_num}. "
            f"Toggling door number {j + 1}."
        )
print("Algorithm has finished.")

for i in range(len(doors)):
    if doors[i]: #since door open = true
        print("Door", i + 1, "is open.")
