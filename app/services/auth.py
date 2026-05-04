class AuthService:
    def __init__(self):
        # In a real application, you might inject a user model here
        # to verify credentials against a database.
        pass

    def login(self, username, password):
        """
        Authenticates the user.
        For demonstration purposes, hardcodes admin/admin.
        """
        if username == "admin" and password == "admin":
            return True
        return False
