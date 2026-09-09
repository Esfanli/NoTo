#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
import uuid
import json
#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
#_________________________________________________________________________________________________#
class Todo:
    def __init__(self,title_name,):
        self.id = uuid.uuid4()
        self.title = title_name
        self.completed = False
    def to_dict(self):
        return{
            "type" : "Todo",
            "id" : str(self.id),
            "title" : self.title,
            "completed" : self.completed
        }
    @classmethod
    def from_dict(cls , data):
        todo = cls(data["title"])
        todo.id = uuid.UUID(data["id"])
        todo.completed = data.get("completed" , False)
        return (todo)

class Note:
    def __init__(self , title , content):
        self.id = str(uuid.uuid4())
        self.title = title
        self.content = content
    def to_dict(self):
        return{
            "type": "Note",
            "id": self.id,
            "title": self.title,
            "content": self.content
        }
    @classmethod
    def from_dict(cls , data):
        note = cls(data["title"] , data["content"])
        note.id = data["id"]
        return(note)
        
class Group:
    def __init__(self,name_group):
        self.id = uuid.uuid4()
        self.name = name_group
        self.children = []
    def to_dict(self):
        return{
            "type" : "Group",
            "id" : str(self.id),
            "name" : self.name,
            "children" : [child.to_dict() for child in self.children]
        }
    @classmethod
    def from_dict(cls , data):
        group = cls(data["name"])
        group.id = uuid.UUID(data["id"])

        for child in data["children"]:
            if(child["type"] == "Todo"):
                group.children.append(Todo.from_dict(child))
            elif child["type"] == "Note":
                group.children.append(Note.from_dict(child))
            elif(child["type"] == "Group"):
                group.children.append(Group.from_dict(child))
        return(group)
#_________________________________________________________________________________________________#
#Esfanli69