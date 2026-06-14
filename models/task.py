class Task:
    """
    Represents a task within a project.
    """

    id_counter = 1

    def __init__(self, title, assigned_to):
        self.task_id = Task.id_counter
        Task.id_counter += 1

        self.title = title
        self.assigned_to = assigned_to
        self.status = "Pending"

    def complete_task(self):
        self.status = "Completed"

    def __str__(self):
        return (
            f"Task ID: {self.task_id} | "
            f"Title: {self.title} | "
            f"Assigned To: {self.assigned_to} | "
            f"Status: {self.status}"
        )