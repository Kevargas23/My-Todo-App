FILEPATH = "Texts/todos.txt"

"""Read a text file and return the list of to-do items"""


def get_todos(filepath = FILEPATH):
    with open(filepath, "r") as file:
        todos_local = file.readlines()
    return todos_local


"""Write the to-do items list in the text file"""


def write_todos(todos_arg, filepath= FILEPATH):
    with open(filepath, "w") as file:
        file.writelines(todos_arg)

if __name__ == "__main__":
    print(get_todos())
