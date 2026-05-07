subscribers = [
    {"name": "Maahi", "plan": "Premium", "monthly_cost": 29},
    {"name": "Maya", "plan": "Basic", "monthly_cost": 9},
    {"name": "Izzie", "plan": "Premium", "monthly_cost": 29},
    {"name": "Riya", "plan": "Gold", "monthly_cost": 49},
    {"name": "Aangi", "plan": "Basic", "monthly_cost": 9},
    {"name": "Avi", "plan": "Premium", "monthly_cost": 29},
    {"name": "Diya", "plan": "Gold", "monthly_cost": 49}
]

monthly_revenue = 0 
total_subscribers = len(subscribers)
highest_cost = 0
user_name = ""

print ("=== SubHub Revenue Report ===")

for user in subscribers:
	monthly_revenue = monthly_revenue + user['monthly_cost']
	if user['monthly_cost'] > highest_cost:
		highest_cost = user['monthly_cost']
		user_name = user['name'] 
	


print (f"Total Subscribers: {total_subscribers}")
print (f"Total monthly revenue: ${monthly_revenue}")
print (f"Total annual revenue: ${monthly_revenue * 12}")
print (f"Average monthly cost: ${monthly_revenue / total_subscribers}")
print (f"Highest payer: {user_name} (${highest_cost})")
