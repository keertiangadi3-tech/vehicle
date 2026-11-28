vehicle = input("Enter vehicle type: ").lower()
hours = float(input("Enter parking hours: "))

if vehicle == "two-wheeler":
    rate = 20
elif vehicle == "four-wheeler":
    rate = 50
elif vehicle == "heavy vehicle":
    rate = 100
else:
    print("Invalid vehicle type")
    exit()

fee = rate * hours

print("Vehicle Type:", vehicle)
print("Parking Duration:", hours, "hours")
print("Parking Fee: Rs.", fee)