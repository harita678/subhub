import json
def load_subscribers(filename):
    try:
        with open(filename) as f:
            subscribers = json.load(f)
            return subscribers
    except FileNotFoundError:
        print(f"Warning: {filename} not found")
        subscribers = []
        return subscribers

def calculate_total_revenue(subscribers):
    total_monthly_revenue = 0
    for subscriber in subscribers:
        total_monthly_revenue += subscriber['monthly_cost']
    return total_monthly_revenue

def save_report(filename, report_data):
    print("=== Subscriber Report ===")

    print(f"Total subscribers: {report_data['total_subscribers']}")
    print(f"Total monthly revenue: {report_data['total_monthly_revenue']}")
    print(f"Total annual revenue: {report_data['total_annual_revenue']}")
   
    with open(filename, "w") as f:
        json.dump(report_data,f, indent=2)

    print(f"Report saved to {filename}")

subscribers = load_subscribers("subscribers.json")
if not subscribers:
    print("subscribers are not available")
    exit()

report = {
"total_subscribers": len(subscribers),
"total_monthly_revenue": calculate_total_revenue(subscribers),
"total_annual_revenue": calculate_total_revenue(subscribers) * 12
}

save_report("report.json", report)
