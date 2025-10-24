import random
import string

def make_password(length=12):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

print(make_password(12))  # change 12 to any length you want