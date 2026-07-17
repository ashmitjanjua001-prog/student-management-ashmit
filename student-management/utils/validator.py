def validate_email(email):
    return "@" in email and "." in email

def validate_name(name):
    return len(name.strip()) > 0

def validate_roll_no(roll_no):
    return len(roll_no.strip()) > 0
