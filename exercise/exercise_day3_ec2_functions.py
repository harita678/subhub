instances = [
    {"id": "i-001", "name": "web-prod-1", "state": "running", "type": "t2.micro", "monthly_cost": 8.50},
    {"id": "i-002", "name": "web-prod-2", "state": "running", "type": "t2.micro", "monthly_cost": 8.50},
    {"id": "i-003", "name": "db-prod", "state": "running", "type": "t2.large", "monthly_cost": 67.00},
    {"id": "i-004", "name": "cache-prod", "state": "stopped", "type": "t2.medium", "monthly_cost": 33.50},
    {"id": "i-005", "name": "test-server", "state": "stopped", "type": "t2.micro", "monthly_cost": 8.50},
    {"id": "i-006", "name": "analytics", "state": "running", "type": "t2.large", "monthly_cost": 67.00},
    {"id": "i-007", "name": "old-staging", "state": "stopped", "type": "t2.medium", "monthly_cost": 33.50},
    {"id": "i-008", "name": "ml-pipeline", "state": "terminated", "type": "t2.xlarge", "monthly_cost": 0.00}
]
def print_header(title):
	print(f"="*35)
	print(f"   {title}   ")
	print(f"="*35)


def print_instances(instance):
    print(f"[{instance['state'].upper()}] {instance['id']} ({instance['name']}) - {instance['type']} - ${instance['monthly_cost']}/mo")

def count_states(instances):
    running_count = 0
    stopped_count = 0
    terminated_count = 0

    for instance in instances:
        if instance['state'] == 'running':
            running_count += 1

        elif instance['state'] == 'stopped':
            stopped_count += 1

        elif instance['state'] == 'terminated':
            terminated_count += 1

        else:
            print("no such state")

    return {"running": running_count, "stopped": stopped_count, "terminated": terminated_count}

def calculate_running_cost(instances):
    total_monthly_cost = 0 
    for instance in instances:
        if instance['state'] == 'running':
            total_monthly_cost += instance['monthly_cost']  
    return total_monthly_cost

def get_unique_types(instances):
    unique_instance_type = set()
    for instance in instances:
        unique_instance_type.add(instance['type'])

    return unique_instance_type

def get_stopped_names(instances):
    stopped_instances = []
    for instance in instances:
        if instance['state'] == 'stopped':
            stopped_instances.append(instance['name'])

    return stopped_instances

print_header("EC2 INSTANCE HEALTH REPORT")

for instance in instances:
    print_instances(instance)

print("--- Instance state counts ---")  
count = count_states(instances)
print(f"Running: {count['running']}" )
print(f"Stopped: {count['stopped']}")
print(f"Terminated: {count['terminated']}")

print(f"Total monthly cost (running only): ${calculate_running_cost(instances)}")

print(f"Unique instance types:  {get_unique_types(instances)}")

print(f"--- Stopped instances (review to save money) ---")
stopped_inst = get_stopped_names(instances)
for si in stopped_inst:
    print(f" - {si}")