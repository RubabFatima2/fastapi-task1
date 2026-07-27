from app.repository.task_repository import (
    get_all_tasks,
    get_by_id,
    add_task,
    update_task,
    delete_task,
    get_stats,
)


def get_tasks(search=None, done=None):
    return get_all_tasks(search, done)


def get_task(task_id: int):
    return get_by_id(task_id)


def create_task(title: str, done: bool):

    if title.strip() == "":
        raise ValueError("Title cannot be empty")

    return add_task(title, done)


def edit_task(task_id: int, title: str, done: bool):

    if title.strip() == "":
        raise ValueError("Title cannot be empty")

    return update_task(task_id, title, done)


def remove_task(task_id: int):
    return delete_task(task_id)


def task_statistics():
    return get_stats()