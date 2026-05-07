servers = [
    {"name": "web-01", "tags": {"env": "prod", "team": "platform"}},
    {"name": "db-01", "tags": {"env": "prod", "team": "data"}}
]

for server in servers:
	print(server['name'])
	print(f"{server['name']}: {server[tag['env']]}
 	print()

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


stopped_instances = []
unique_instance_type = set()
running_monthly_cost=0
running = 0
stopped = 0
terminated = 0
print(f"="*35)
print("   EC2 INSTANCE HEALTH REPORT   ")
print(f"="*35)


for instance in instances:
	print(f"[{instance['state']}] {instance['id']} ({instance['name']}) - {instance['type']} - ${instance['monthly_cost']}/mo")
	unique_instance_type.add(instance['type'])	
	if instance['state'] == 'running':
		running += 1
		running_monthly_cost += instance['monthly_cost'] 
	elif instance['state'] == 'stopped':
		stopped += 1
		stopped_instances.append(instance['name'])
	elif instance['state'] == 'terminated':
		terminated += 1
	else:
		printf("no such state")

print(f"--- Instance state counts ---")
print(f"Running: {running}")
print(f"Stopped: {stopped}")
print(f"Terminated: {terminated}")

print(f"--- cost summary ---")
print(f"Total monthly cost (running only): ${running_monthly_cost}")

print(f"--- Instance types in use ---")
print(unique_instance_type)

print(f"--- Stopped instances (review these to save money) ---")
for i in stopped_instances:
	print(f"	- {i}")
