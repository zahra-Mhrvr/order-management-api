class EmailAddress:

    def __init__(self, email):

        if "@" not in email:
            raise ValueError(
                "Invalid email"
            )

        self.email = email