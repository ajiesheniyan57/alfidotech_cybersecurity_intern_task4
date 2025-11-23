import bcrypt

def secure_password_storage():
    # 1. The user creates a password (e.g., during signup)
    user_password = "MySecurePassword123!"
    
    # 2. The system generates a "salt" and hashes the password
    # The salt ensures that even identical passwords result in different hashes.
    bytes_password = user_password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(bytes_password, salt)
    
    print(f"Original Password: {user_password}")
    print(f"Stored Hash (Salt + Hash): {hashed_password}")
    print("-" * 30)

    # 3. Verification (e.g., during login)
    # The system hashes the input and compares it to the stored hash.
    login_attempt = input("Enter password to login: ")
    bytes_attempt = login_attempt.encode('utf-8')
    
    if bcrypt.checkpw(bytes_attempt, hashed_password):
        print("✅ Access Granted: Password matches.")
    else:
        print("❌ Access Denied: Password incorrect.")

if __name__ == "__main__":
    secure_password_storage()