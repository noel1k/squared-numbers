#programme to show squared numbers between your number and 100
your_number = int(input("please input number here: "))

for x in range (your_number, 101):
    total = x * x
    print ("{} squared equals {}".format(your_number, total))
    your_number += 1
        
