def is_cyclic(employee, new_manager):
    current = new_manager

    while current:
        if current.id == employee.id:
            return True
        current = current.manager

    return False
