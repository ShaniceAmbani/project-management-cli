class Project:
    """
    Represents a project belonging to a user.
    """

    id_counter = 1

    def __init__(self, title, description, due_date):
        self.project_id = Project.id_counter
        Project.id_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date

        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def __str__(self):
        return (
            f"Project ID: {self.project_id} | "
            f"Title: {self.title} | "
            f"Due: {self.due_date}"
        )