import json

def load_resources(filename):
    content = []
    try:
        with open(filename) as f:
            content = json.load(f)
            return content
    except FileNotFoundError:
        print(f"{filename} not found")
        return content
    
def cost_by_region(resources):
    region_cost = {}
    regions = []
    for resource in resources:
        regions = resource['region']
        if regions in region_cost:
            region_cost[regions] += resource['monthly_cost']
        else:
            region_cost[regions] = resource['monthly_cost']
    return region_cost 

def cost_by_type(resources):
    type_cost = {}
    
    for resource in resources:
        types = resource['type']
        if types in type_cost:
            type_cost[types] += resource['monthly_cost']
        else:
            type_cost[types] = 0
    return type_cost


def find_monthly_cost(resources):
    monthly_cost = 0
    for resource in resources:
        monthly_cost += resource['monthly_cost']
    return monthly_cost


def save_report(filename, report):
    with open(filename, "w") as f:
        json.dump(report,f, indent=2 )

def print_report(filename, report):
    print("=== AWS Monthly Cost Report ===")
    print(f"Total resources: {report['total_resources']}")
    print(f"Total monthly cost: {report['total_monthly_cost']:.2f}")
    print("--- By Region ---")
    print(f"us-east-1: ${report['cost_by_region']['us-east-1']:.2f}")
    print(f"us-west-2: ${report['cost_by_region']['us-west-2']:.2f}")
    print(f"eu-west-1: ${report['cost_by_region']['eu-west-1']:.2f}")

all_resources = load_resources("resources.json")
if not all_resources:
    print("file has no record")
    exit
report = {"total_resources": len(all_resources),"total_monthly_cost": find_monthly_cost(all_resources), "cost_by_region": cost_by_region(all_resources),"cost_by_type": cost_by_type(all_resources)}
save_report("cost_report.json", report)
print_report("cost_report.json", report)

