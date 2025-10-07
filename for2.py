# areas list
areas = [11.25, 18.0, 20.0, 10.75, 9.50, 15, 16, 10, 5]

# Code the for loop
# index + 1 para hindi mag start sa 0, instead, sa 1
for index, area in enumerate(areas) :
    print("room " + str(index + 1) + ": " + str(area))