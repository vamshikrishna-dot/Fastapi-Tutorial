password = "admin123"

def get_user(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return query

def calculate_total(items=[]):
    return sum(items)
