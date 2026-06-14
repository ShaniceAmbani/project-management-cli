import argparse
from rich.console import Console

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import save_data, load_data

console = Console()


# -------------------------
# USERS
# -------------------------
def add_user(name, email):
    users = load_data()

    users.append(User(name, email).to_dict())

    save_data(users)

    console.print(f"[green]User '{name}' added successfully![/green]")


def list_users():
    users = load_data()

    if not users:
        console.print("[red]No users found.[/red]")
        return

    console.print("\n[bold cyan]Users:[/bold cyan]\n")

    for user in users:
        u = User.from_dict(user)
        console.print(f"[yellow]{u}[/yellow]")


# -------------------------
# PROJECTS
# -------------------------
def add_project(user_name, title, description, due_date):
    users = load_data()

    for user in users:
        if user["name"] == user_name:

            if "projects" not in user:
                user["projects"] = []

            project = Project(title, description, due_date)

            user["projects"].append({
                "project_id": project.project_id,
                "title": project.title,
                "description": project.description,
                "due_date": project.due_date,
                "tasks": []
            })

            save_data(users)

            console.print(f"[green]Project '{title}' added to {user_name}[/green]")
            return

    console.print("[red]User not found![/red]")


def list_projects(user_name):
    users = load_data()

    for user in users:
        if user["name"] == user_name:

            projects = user.get("projects", [])

            if not projects:
                console.print("[red]No projects found.[/red]")
                return

            console.print(f"\n[bold cyan]Projects for {user_name}:[/bold cyan]\n")

            for p in projects:
                console.print(
                    f"[yellow]{p['project_id']}[/yellow] | "
                    f"{p['title']} | {p['due_date']}"
                )
            return

    console.print("[red]User not found![/red]")


# -------------------------
# TASKS
# -------------------------
def add_task(user_name, project_title, title, assigned_to):
    users = load_data()

    for user in users:
        if user["name"] == user_name:

            for project in user.get("projects", []):
                if project["title"] == project_title:

                    task = Task(title, assigned_to)

                    project["tasks"].append({
                        "task_id": task.task_id,
                        "title": task.title,
                        "assigned_to": task.assigned_to,
                        "status": task.status
                    })

                    save_data(users)

                    console.print(
                        f"[green]Task '{title}' added to '{project_title}'[/green]"
                    )
                    return

    console.print("[red]User or Project not found![/red]")


def list_tasks(user_name, project_title):
    users = load_data()

    for user in users:
        if user["name"] == user_name:

            for project in user.get("projects", []):
                if project["title"] == project_title:

                    tasks = project.get("tasks", [])

                    if not tasks:
                        console.print("[red]No tasks found.[/red]")
                        return

                    console.print(
                        f"\n[bold cyan]Tasks for {project_title}:[/bold cyan]\n"
                    )

                    for t in tasks:
                        console.print(
                            f"{t['task_id']} | {t['title']} | "
                            f"{t['assigned_to']} | [blue]{t['status']}[/blue]"
                        )
                    return

    console.print("[red]User or Project not found![/red]")


def complete_task(user_name, project_title, task_id):
    users = load_data()

    for user in users:
        if user["name"] == user_name:

            for project in user.get("projects", []):
                if project["title"] == project_title:

                    for task in project.get("tasks", []):

                        if str(task["task_id"]) == str(task_id):
                            task["status"] = "Completed"
                            save_data(users)

                            console.print(
                                f"[green]Task {task_id} marked as completed[/green]"
                            )
                            return

    console.print("[red]Task not found![/red]")


# -------------------------
# CLI
# -------------------------
def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")

    subparsers = parser.add_subparsers(dest="command")

    # users
    subparsers.add_parser("list-users")

    add_user_parser = subparsers.add_parser("add-user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)

    # projects
    add_project_parser = subparsers.add_parser("add-project")
    add_project_parser.add_argument("--user", required=True)
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument("--description", required=True)
    add_project_parser.add_argument("--due_date", required=True)

    list_projects_parser = subparsers.add_parser("list-projects")
    list_projects_parser.add_argument("--user", required=True)

    # tasks
    add_task_parser = subparsers.add_parser("add-task")
    add_task_parser.add_argument("--user", required=True)
    add_task_parser.add_argument("--project", required=True)
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument("--assigned", required=True)

    list_tasks_parser = subparsers.add_parser("list-tasks")
    list_tasks_parser.add_argument("--user", required=True)
    list_tasks_parser.add_argument("--project", required=True)

    complete_task_parser = subparsers.add_parser("complete-task")
    complete_task_parser.add_argument("--user", required=True)
    complete_task_parser.add_argument("--project", required=True)
    complete_task_parser.add_argument("--task_id", required=True)

    args = parser.parse_args()

    if args.command == "add-user":
        add_user(args.name, args.email)

    elif args.command == "list-users":
        list_users()

    elif args.command == "add-project":
        add_project(args.user, args.title, args.description, args.due_date)

    elif args.command == "list-projects":
        list_projects(args.user)

    elif args.command == "add-task":
        add_task(args.user, args.project, args.title, args.assigned)

    elif args.command == "list-tasks":
        list_tasks(args.user, args.project)

    elif args.command == "complete-task":
        complete_task(args.user, args.project, args.task_id)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()