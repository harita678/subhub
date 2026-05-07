#learning about dictionaries and lists

user1 = {
"name": "Maahi",
"email": "maahi@gmail.com",
"plan": "Basic",
"monthly_cost": 12}

user2 = {
"name": "Maya",
"email": "maya@gmail.com",
"plan": "Premium",
"monthly_cost": 15}

subscribers = [user1, user2]

print (f"list of subscribers {subscribers}")

print (f"email of user2: {subscribers[1]['email']}")

user1 ["plan"] = "Premium"

print (f"user1 with changed plan: {user1}")

user2 ["country"] = "Canada"

print (f"user2 after adding country: {user2}")

subscribers.remove(user1)

print (f"Final subscriber list: {subscribers}")

