import json
def read_log_file(filename):
    content =[]
    try:
        with open(filename) as f:
            for line in f:
                content.append(line.strip())


    except FileNotFoundError:
        print(f"File not found: {filename}")
        return content
    return content

def count_log_levels(lines):
    log_level_count = {}
    log_level = ["INFO", "ERROR", "WARN"]
    for line in lines:
        for level in log_level:
            if level in line:
                if level in log_level_count:
                    log_level_count[level] += 1
                else:
                    log_level_count[level] = 1    
    
    return log_level_count

def save_summary(filename, summary):
    with open(filename,"w") as f:
        json.dump(summary, f, indent=2)

def print_summary(summary, file_name):
    print("=== Log File Summary ===")
    for key, value in summary.items():
        print(f"{key}: {value}")
    print(f"Summary saved to {file_name}")

file_content = read_log_file("server1.log")

if not file_content:
    print("File is empty")
    exit()
print(count_log_levels(file_content))
print_summary(count_log_levels(file_content),"log_summary.json")
save_summary("log_summary.json", count_log_levels(file_content))



