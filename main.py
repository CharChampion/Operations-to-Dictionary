a = {"Name": "Charvik", "Age": 14, "Car": "Lamborghini"}
print(a)
print(a["Name"])
a["Car"] = "Rolls Royce"
print(a)
a["Country"] = "Antarctica"
print(a)
a.pop("Age")
a.clear()