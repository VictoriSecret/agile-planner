def add_task(tasks, title, priority, due): 
    tasks.append({"title": title, "priority": priority, "due": due, "done": False}) 
    return tasks 
