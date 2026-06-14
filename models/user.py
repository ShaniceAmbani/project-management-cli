from models.person import Person


class User(Person):
    """
    Represents a system user.
    """

    id_counter = 1

    def __init__(self, name, email):
        super().__init__(name, email)

        self.user_id = User.id_counter
        User.id_counter += 1

        self.projects = []

    def add_project(self, project):
        self.projects.append(project)

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(
            data["name"],
            data["email"]
        )

        user.user_id = data["user_id"]

        return user

    def __str__(self):
        return (
            f"User ID: {self.user_id} | "
            f"Name: {self.name} | "
            f"Email: {self.email}"
        )