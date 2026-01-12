def check_access(age):
    if age < 0 or age > 120:
        return "Invalid age"
    elif age >= 18:
        return "Access granted"
    else:
        return "Access denied"
