import time

requests = {}
LIMIT = 5
TIME_WINDOW = 60

def is_allowed (user_id) :
    current_time = time.time()

    if user_id not in requests:
        requests[user_id] = []

    requests[user_id]=[t  for t in requests[user_id] if current_time - t < TIME_WINDOW]

    if len(requests[user_id]) < LIMIT:
        requests[user_id].append(current_time)
        return True
    else:
        return False

if __name__ == '__main__':
    # Test the rate limiting function
    user_id = 'test_user'
    for i in range(7):
        allowed = is_allowed(user_id)
        print(f"Request {i+1}: Allowed = {allowed}")
        time.sleep(1)  # Simulate time between requests
    
    