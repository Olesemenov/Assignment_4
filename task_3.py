import json

total_time_ms = 0
total_iterations = 0
def analyze_methods(data):
    methods = {}
    for experiment in data:
        method = experiment['method'].values()
        error = experiment['error'].values()
        iterations = experiment['iterations'].values()
        time = experiment['time_ms'].values()
        if method not in methods:
            methods[method] = {
                "max_error": error,
                "total_iterations": iterations,
                "total_time_ms": time
            }
        methods[method]["total_time_ms"] += time
        methods[method]["total_iterations"] += iterations
        methods[method]["max_error"] = error
    return(methods)


with open("experiments_data.json", 'r', encoding=("utf-8")) as file:
    data_set = json.load(file)
print(analyze_methods(data_set))