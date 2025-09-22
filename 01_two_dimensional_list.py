two_dimensional_list = [
    [10,20,30],
    [40,50,60],
    [70,80,90],
    [100,110,120]

]
for main_list in two_dimensional_list:
    print(main_list)  
    for secondary_list in main_list:
        print(secondary_list) # This will print each element in the secondary list
print("===================================")
for main_list in two_dimensional_list:
    #print(main_list)  
    for secondary_list in main_list:
        print(secondary_list, end=" ") # This will print each element in the secondary list in the same line
    print() # This will print a new line after each main list