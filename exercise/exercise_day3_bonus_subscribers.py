subscribers = [
    {"name": "Maahi", "email": "maahi@gmail.com", "plan": "Premium", "monthly_cost": 29, "country": "Canada"},
    {"name": "Maya", "email": "maya@gmail.com", "plan": "Basic", "monthly_cost": 9, "country": "USA"},
    {"name": "Izzie", "email": "izzie@gmail.com", "plan": "Premium", "monthly_cost": 29, "country": "Canada"},
    {"name": "Riya", "email": "riya@gmail.com", "plan": "Gold", "monthly_cost": 49, "country": "India"},
    {"name": "Aangi", "email": "aangi@gmail.com", "plan": "Basic", "monthly_cost": 9, "country": "Canada"},
    {"name": "Avi", "email": "avi@gmail.com", "plan": "Premium", "monthly_cost": 29, "country": "USA"},
    {"name": "Diya", "email": "diya@gmail.com", "plan": "Gold", "monthly_cost": 49, "country": "India"},
    {"name": "Krish", "email": "krish@gmail.com", "plan": "Basic", "monthly_cost": 9, "country": "USA"}
]


def get_subscribers_by_plan(subscribers, plan_name):
    plan_subscribers = []
    
    for subscriber in subscribers:
        if subscriber['plan'] == plan_name:
            plan_subscribers.append(subscriber)
        
    #print(plan_subscribers)
    return plan_subscribers
    



def get_subscribers_by_country(subscribers, country):
    subscriber_names = []
    for subscriber in subscribers:
        if subscriber['country'] == country:
            subscriber_names.append(subscriber['name'])

    return subscriber_names


def calculate_revenue_by_plan(subscribers):
    revenue = {}
    premium_revenue = 0
    basic_revenue = 0
    gold_revenue = 0
    for subscriber in subscribers:
        if subscriber['plan'] == "Premium":
            premium_revenue += subscriber['monthly_cost']
            revenue["Premium"] = premium_revenue
        elif subscriber['plan'] == "Basic":
            basic_revenue += subscriber['monthly_cost']
            revenue["Basic"] = basic_revenue
        else :
            gold_revenue += subscriber['monthly_cost']
            revenue["Gold"] = gold_revenue

    return revenue


def get_unique_countries(subscribers):
    countries = set()
    for subscriber in subscribers:
        countries.add(subscriber['country'])

    return countries
        

def find_highest_payer(subscribers):
    highest_cost = 0
    highest_touple =()
    for subscriber in subscribers:
        if subscriber['monthly_cost'] > highest_cost:
            highest_cost = subscriber['monthly_cost']
            highest_touple = (subscriber['name'], highest_cost)

    return (highest_touple)


def print_subscriber_card(subscriber):
    
        print(f"-"*35)
        print(f"Name: {subscriber['name']}")
        print(f"Email: {subscriber['email']}")
        print(f"Plan: {subscriber['plan']} (${subscriber['monthly_cost']}/mo)")
        print(f"Country: {subscriber['country']}")
        print(f"-"*35)


print("=== SUBHUB SUBSCRIBER MANAGER ===")

print("--- All Premium Subscribers ---")
for subscriber in subscribers:
    if subscriber['plan'] == "Premium":
        print_subscriber_card(subscriber)


canada_subscribers = get_subscribers_by_country(subscribers,"Canada")
indian_subscribers = get_subscribers_by_country(subscribers,"India")
usa_subscribers = get_subscribers_by_country(subscribers,"USA")
print(f"Canadian subscribers: {canada_subscribers}")
print(f"Indian subscribers: {indian_subscribers}")
print(f"USA subscribers: {usa_subscribers}")

print("--- Revenue by Plan ---")
revenue_by_plan = calculate_revenue_by_plan(subscribers)
for key, value in revenue_by_plan.items():
    print(f"{key}: {value}")

print("--- Unique Countries ---")
print(get_unique_countries(subscribers))

print(f"Top payer: {find_highest_payer(subscribers)}" )