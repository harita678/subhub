subscribers = [
{"name": "Maahi", "Plan": "Premium"},
{"name": "Maya", "Plan": "Basic"},
{"name": "Izzie", "Plan": "Premium"},
{"name": "Riya", "Plan": "Gold"},
{"name": "Angi", "Plan": "Basic"},
{"name": "Avi", "Plan": "Premium"},
{"name": "Diya", "Plan": "Gold"}
]

premium_plan = 0
basic_plan = 0
gold_plan = 0
total_subscribers = len(subscribers)

print ("=== Subhub Plan Summary ===")

for user in subscribers:
	if user["Plan"] == "Premium":
		premium_plan += 1
	elif user["Plan"] == "Basic":
		basic_plan += 1
	elif user["Plan"] == "Gold":
		gold_plan += 1
	else:
		print("no such plans")

print(f" Premium: {premium_plan}")
print(f"Basic: {basic_plan}")		 
print(f"Gold: {gold_plan}")
print(f"Total subscribers: {total_subscribers}")
