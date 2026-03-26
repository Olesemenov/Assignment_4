

total_time_ms = 0
total_iterations = 0
def analyze_methods(data):
    methods = {}
    for experiment in data.values(file):
        method = experiment['method']
        error = experiment['error']
        iterations = experiment['iterations']
        time = experiment['time_ms']
        max_error = max(error)
        total_time_ms+=time
        total_iterations+=iterations