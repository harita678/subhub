import requests
import json

def fetch_users():
    try:
        url = "https://jsonplaceholder.typicode.com/users/"
        response = requests.get(url, timeout=(5))
        response.raise_for_status()
        users = response.json()
        return users
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: {e}")
        return []
    except requests.exceptions.Timeout as e:
        print(f"Timeout error: {e}")
        return []
    except requests.exceptions.RequestException as e:
        print(f"Network error {e}")
        return []
    
def  fetch_posts_for_user(user_id):
    
    try:
        url = "https://jsonplaceholder.typicode.com/posts/"
        userId = {"userId":user_id}
        response = requests.get(url,params=userId, timeout=(5))
        user = response.json()
        return user
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
        return []
    except requests.exceptions.Timeout as e:
        print(f"Timout Error: {e}")
        return []
    except requests.exceptions.RequestException as e:
        print(f"Netwrok Error: {e}")
        return []

def build_report(users):

    user_report =[]
    for user in users: 
        user_report.append({"name" : user["name"], "company" : user["company"]["name"], 'post_count': len(fetch_posts_for_user(user['id']))   })
    return user_report
    
def print_report(reports, file_name):
    print(f"=== User Activity Report ===")
    for  report in reports:
        print(f"{report['name']} ({report['company']}): {report['post_count']} posts ")
    print(f"Report save to {file_name}")

def save_report(reports,file_name):
    with open(file_name, "w") as f:
        json.dump(reports, f, indent=2)

users = fetch_users()
if not users:
    print("File is empty")
    exit()  

save_report(build_report(users),"api_report.json")
print_report(build_report(users),"api_report.json")

