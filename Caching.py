cache = {}

def get_data(key):
    if key in cache:
        return cache[key]
    
    data = fetch_from_appi(key)
    cache[key] = data       
    return data