import json

def analyze_methods(data):
    methods = {}
    for experiment in data:
        method = experiment['method']
        error = experiment['error']
        iterations = experiment['iteration']
        time = experiment['time_ms']
        if method not in methods:
            methods[method] = {
                "max_error": error,
                "total_iterations": 0,
                "total_time_ms": 0
            }
        methods[method]["total_time_ms"] += time
        methods[method]["total_iterations"] += iterations
        if error> methods[method]["max_error"]:
            methods[method]["max_error"] = error
    return(methods)


with open("experiments_data.json", 'r', encoding=("utf-8")) as file:
    data_set = json.load(file)
results = analyze_methods(data_set)
print(json.dumps(results, indent=1))