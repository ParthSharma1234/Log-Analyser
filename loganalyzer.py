#MINI LOG ANALYZER SYSTEM:-
'''
Req1:- Read->logs using generator
Req2:- Filter logs using comprehensions
Req3:- Measure performance of function using decorator
'''

import time
def time_it(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"[{func.__name__}] took {end - start:.6f} seconds")
        return result
    return wrapper

def read_logs(file_path):
    with open(file_path, "r") as f:
        for line in f:
            yield line.strip()

@time_it
def extract_error_logs(file_path):
    return [line for line in read_logs(file_path) if ",ERROR," in line]
@time_it
def unique_log_levels(file_path):
    return {line.split(",")[1] for line in read_logs(file_path)}
@time_it
def log_level_counts(file_path):
    levels = [line.split(",")[1] for line in read_logs(file_path)]
    return {lvl: levels.count(lvl) for lvl in set(levels)}
@time_it
def error_code_counts(file_path):
    return {
        code: codes.count(code)
        for codes in [[line.split("code=")[1]] for line in read_logs(file_path) if "code=" in line]
        for code in codes
    }

def filter_logs(file_path, level):
    return (line for line in read_logs(file_path) if f",{level}," in line)

if __name__ == "__main__":
    file_path = "server.log"

    print("ERROR Logs:", extract_error_logs(file_path))
    print("Unique Levels:", unique_log_levels(file_path))
    print("Level Counts:", log_level_counts(file_path))
    print("Error Code Counts:", error_code_counts(file_path))
    print("Filtered ERROR logs (generator):")
    for log in filter_logs(file_path, "ERROR"):
        print(log)
