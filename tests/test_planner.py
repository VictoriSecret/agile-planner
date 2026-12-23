def test_add_task(): 
    tasks = [] 
    add_task(tasks, "Задача 1", "высокий", "2026-12-31") 
    assert len(tasks) == 1 
