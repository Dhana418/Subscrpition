import mysql.connector
import bcrypt

def login():
    # Get user input
    username = input("Username: ")
    password = input("Password: ").encode('utf-8')
    
    try:
        # Connect to database
        db = mysql.connector.connect(
            host="localhost",
            user="root",  # Your MySQL username
            password="",   # Your MySQL password
            database="login_db"
        )
        
        cursor = db.cursor()
        
        # Get user from database
        query = "SELECT password_hash FROM users WHERE username = %s"
        cursor.execute(query, (username,))
        result = cursor.fetchone()
        
        if result:
            stored_hash = result[0].encode('utf-8')
            
            # Verify password
            if bcrypt.checkpw(password, stored_hash):
                print("✅ Login successful!")
            else:
                print("❌ Invalid password!")
        else:
            print("❌ User not found!")
            
    except mysql.connector.Error as err:
        print(f"Database error: {err}")
    finally:
        if 'db' in locals() and db.is_connected():
            cursor.close()
            db.close()

if __name__ == "__main__":
    login()