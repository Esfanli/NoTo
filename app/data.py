import json
import uuid
from models import Todo,Group,Note
#----------------------------------
# data save function
def save_data(main_list):
    try:
        print(main_list)
        data = [item.to_dict() for item in main_list]
        with open("todo_data.json","w") as file:
            json.dump(data , file , indent=4)
    except OSError:
        print("Error: Could not save data.")

# data load functin
def load_data():
    try:
        with open("todo_data.json" , "r" ) as file:
            data = json.load(file)
        return(data)
    except FileNotFoundError:
        print("data file not found")
        return([])
    except json.JSONDecodeError:
        print("data file is corrupted")
        return([])

# objects data load function
def load_objects():
    data = load_data()

    main_list = []

    for item in data:
        if(item["type"] == "Todo"):
            main_list.append(Todo.from_dict(item))
        elif(item["type"] == "Group"):
            main_list.append(Group.from_dict(item))
        elif(item["type"] == "Note"):
            main_list.append(Note.from_dict(item))
    return(main_list)

#Esfanli43