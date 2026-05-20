import dbmanager as dbm

class Person:
    """
    Data model representing a system user.
    Acts as a clean object-oriented wrapper around raw database row data.
    """
    def __init__(self, email, password):
        self.email = email        # The unique identifier for the user (used as the lookup key)
        self.password = password  # The plain text password string used for authentication checks

def get_person(email_attempt):
    """
    Factory function to fetch user data and convert it into an object.
    
    1. Queries the database layer using the provided email string.
    2. If a matching row is found (user is not None), it unpacks the raw 
        dictionary fields into a new 'Person' class instance.
    3. If no matching row exists, it safely returns None to signify the user doesn't exist.
    """
    # Execute the database lookup via your custom dbmanager module
    user = dbm.get_user_by_email(email_attempt)
    
    # Inline ternary check: returns instantiated Person object if user exists, otherwise None
    return Person(user['email'], user['password']) if user else None