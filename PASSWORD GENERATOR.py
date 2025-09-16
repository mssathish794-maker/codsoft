import random
import string

def generate_password(length):
    # Define the characters to choose from
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate a random password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Step 1: User Input
length = int(input("Enter the desired length of the password: "))

# Step 2: Generate Password
password = generate_password(length)

# Step 3: Display the Password
print("Your generated password is:", password)
