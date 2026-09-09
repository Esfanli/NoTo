from models import Todo,Group,Note
from data import save_data
import json
#----------------------display function----------------------------------
# display function
def display(items , level=0):
    for item in items:
        space = " "*level
        if isinstance(item , Todo):

            if(item.completed):
                print(f"\033[1;36m{space} |- Todo: {item.title} ✅\033[0m")
            else:
                print(f"\033[1;36m{space} |- Todo: {item.title} ▢\033[0m")
        elif isinstance(item,Group):
            print(f"\033[1;38m{space} |- Group: {item.name}\033[0m")
            display(item.children , level+1)
        elif(item,Note):
            print(f"\033[1;38m{space} |- Note: {item.title}\033[0m")

#----------------------group menu-----------------------------
# group menu
def group_menu(group , main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        print("\033[1;36m")
        print("Group Menu".center(0))
        print("\033[0m")
        display(group.children)
        print("\n1. open group")
        print("2. open note")
        print("3. Add Todo")
        print("4. Add group")
        print("5. Add Note")
        print("6. Delete")
        print("7. Edit")
        print("8. Complete Todo")
        print("9. Back ")
        print("10. Exit")
        try:
            print("\033[1;32m")
            print("------------------------------".center(0))
            choice = int(input("\:>> "))
            print("\033[0m")
        except ValueError:
            print("Invalid choice")
            continue
        if  choice == 1:
            selected = open_group(group)
            if(selected is not None):
                group_menu(selected,main_list)
        elif choice == 2:
            note = select_note(group.children)
            if note is not None:
                note_menu(note , group.children , main_list)
        elif choice == 3:
            add_todo(group,main_list)
        elif choice == 4:
            add_group(group,main_list,)
        elif choice == 5:
            add_note(group.children , main_list)
        elif choice == 6:
            delete_item(group.children ,main_list)
        elif choice == 7:
            edit_item(group.children ,main_list)
        elif choice == 8:
            toggle_todo(group.children,main_list)
        elif choice == 9:
            break
        elif choice == 10:
            save_data(main_list)
            print("\ngoodnight")
            raise SystemExit
        else:
            print("try again child")
            continue

#------------------------group functions------------
# selcted function
def select_group(main_list):
    display(main_list)
    choice = input("\n:>> ")

    def search(items):
        for item in items:
            if isinstance(item , Group):
                if(item.name == choice):
                    return(item)
                result = search(item.children)
                if(result is not None):
                    return(result)
        return(None)
    if search(main_list) is None:
        print("Group not found")
    return(search(main_list))

# select group function for app.py
def select_group_app(main_list):
    while True:
        groups=[]
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        print("\033[1;36m")
        print("selected group".center(0))
        print("\033[0m")

        for item in main_list:
            if isinstance(item , Group):
                groups.append(item)
        if not groups:
            print("no group found")
            continue

        # groups index 
        for i ,group in enumerate(groups,start=1):
            print(f"{i}. {group.name}")
        print(f"{i+1}. back")
        try:
            choice = int(input(":>> "))
        except ValueError:
            print("\nInvalid choice.")
            continue
        if(1<= choice <= len(groups)):
            group_menu(groups[choice - 1],main_list)
            return
        elif(choice==(i+1)):
            break
        print("invalid choice.")

# open group function
def open_group(group):
    display(group.children)
    while True:
        choice = input("\nSelect: ") 
        for item in group.children:
            if isinstance(item , Group):
                if(item.name == choice):
                    return(item)
        print("bro! this title/name not found")
        back = input("you have back? (y/n) : ")
        if(back == "y"):
            return(None)
        else:
            print("try again child")
            continue 

# add new group function
def add_group(group, main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        name = input("\nEnter Group name (or back) : ")
        if not name.strip():
            print("group name cannot be empty")
            continue
        elif(name == "back"):
            break
        # checking name
        else:
            i=0
            for item in group.children:
                if (isinstance(item , Group) and item.name == name):
                    print("\n this group already exists. ")
                    i = 1
                    break
            if(i==1):
                continue
                
        new_group = Group(name)
        group.children.append(new_group)
        save_data(main_list)
        print(f"\n{name} group created.")

#---------------------------todo functions-----------------------------
# add new todo function
def add_todo(group , main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        display(main_list)
        title = input("\nEnter ToDo title (or back): ")
        if not title.strip():
            print("todo title cannot be empty")
            continue
        elif(title == "back"):
            break
        # checking title
        else:
            i=0
            for item in group.children:
                if (isinstance(item , Todo) and item.title == title):
                    print("\nthis todo already exists.\n")
                    i = 1
                    break
            if(i==1):
                continue
            else:
                print("nice")        

        todo = Todo(title)
        group.children.append(todo)
        save_data(main_list)
        print(f"\n{title} todo created.")
# toggle for ToDo
def toggle_todo(items, main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        display(items)
        chocie = input("\nEnter todo name/back: ")
        if not chocie.strip():
            print("this key cannot be empty.")
            continue
        elif(chocie=="back"):
            break
        for item in items:
            if(isinstance(item , Todo)):
                if(chocie == item.title):
                    item.completed = not item.completed
                    save_data(main_list)

                    if(item.completed):
                        print("\ntodo completed\n")
                        continue
                    else:
                        print("\ntodo marked as incomplete\n")
                        continue
                else:
                    print("todo not found")
                    break        

#--------------------------delete&edit functions for group&todo--------------------------------
# delete item
def delete_item(items , main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        display(items)
        print(("\n1.delete todo\n2.delete group\n3.delete note\n4.back"))
        try:
            cntr = int(input(":>> "))
        except ValueError:
            print("ho bro! enter index number.")
            continue 
       
        if(cntr == 1):
            del_title = input("\nEnter todo title for delete: ")
            if not del_title.strip():
                print("todo title cannot be empty.")
                continue
            for item in items:
                if(isinstance(item,Todo)):
                    if(item.title == del_title):
                        confirm = input("are you sure you want to delete this todo? (y/n):")
                        if(confirm.lower() != "y"):
                             print("OK")
                             break
                        items.remove(item)
                        save_data(main_list)
                        print("item(ToDo) remove successfully")
                        break
            if(del_title.strip() and del_title != item.title):
                print("item not found")
                continue
        elif(cntr == 2):
            del_name = input("Enter group name for delete: ")
            if not del_name.strip():
                print("group name cannot be empty.")
                continue
            for item in items:            
                if(isinstance(item,Group)):
                    if(item.name == del_name):
                        if(item.children):
                            confirm = input("\nthis group is not empty. are you sure? (y/n): ")
                            if (confirm.lower() != "y"):
                                break
                        items.remove(item)
                        save_data(main_list)
                        print("item(group) remove")
                        break
            if(del_name.strip() and del_name != item.name):
                print("item not found")
                continue
        elif(cntr==3):
            del_Note = input("\nEnter note title for delete: ")
            if not del_Note.strip():
                print("note title cannot be empty.")
                continue
            for item in items:
                if(isinstance(item,Note)):
                    if(item.title == del_Note):
                        delete_note(item,items,main_list)
                        break
            if(del_Note.strip() and del_Note != item.title):
                print("item not found")
                continue
                       
        elif(cntr == 4):
            break
        else:           
            print("invalid choice.")

# title/name edit function
def edit_item(items , main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        display(items)
        print(("\n1.edit todo\n2.edit group\n3.edit note\n4.back"))
        try:
            cntr = int(input(":>> "))
        except ValueError:
            print("this key cannot be empty.")
            continue 
             
        if(cntr == 1):
            choice = input("\nEnter item name to edit or back (item name/back): ") 
            if not choice.strip():
                print("item name cannot ne empty.")
                continue
            for item in items:
                if(isinstance(item,Todo)):
                    if(item.title == choice):
                        new_Ttitle = input("\nEnter new todo title: ")
                        if not new_Ttitle.strip():
                            print("Title cannot be empty.")
                            again = input("Try again? (y/n): ")
                            if(again == "n"):
                                break
                            elif(again == "y"):
                                continue
                            else:
                                print("oh god, live me bro\n")
                                continue
                        i=0
                        for cnt in items:
                            if (isinstance(cnt , Todo) and cnt.title == new_Ttitle):
                                print("\nthis todo already exists.\n")
                                i = 1
                                break
                        if(i==1):
                            break    
                        else:
                            print("nice")
                        item.title = new_Ttitle
                        save_data(main_list)
                        break
        elif(cntr == 2):
            choice = input("\nEnter item name to edit or back (item name/back): ") 
            if not choice.strip():
                print("item name cannot ne empty.")
                continue
            for item in items:
                if(isinstance(item,Group)):
                    if(item.name == choice):
                        new_name = input("\nEnter new group name: ")
                        if not new_name.strip():
                            print("Title cannot be empty.")
                            again = input("Try again? (y/n): ")
                            if(again == "n"):
                                break
                            elif(again == "y"):
                                continue
                            else:
                                print("oh god, live me bro\n")
                                continue
                        i=0
                        for cnt in items:
                            if (isinstance(cnt , Group) and cnt.name == new_name):
                                print("\nthis todo already exists.\n")
                                i = 1
                                break
                        if(i==1):
                            break    
                        else:
                            print("nice")
                        item.name = new_name
                        save_data(main_list)
                        break
        elif(cntr == 3):
            choice = input("\nEnter item name to edit or back (item name/back): ") 
            if not choice.strip():
                print("item name cannot ne empty.")
                continue
            for item in items:
                if(isinstance(item , Note)):
                    if(item.title == choice):
                        edit_note(item , main_list)
                        break
                                    
        elif(cntr == 4):
            break
        else:
            continue

#-------------------------note menu function------------------
# note menu
def note_menu(note,items , main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        print("\033[1;36m")
        print("Note Menu".center(0))
        print("\033[0m")
        print(f"Title= {note.title}")
        print(f"Content=\n{note.content}")
        print("1.Edit\n2.Delete\n3.Back")
        try: 
            cho = int(input(":>> "))
        except ValueError:
            print("Invalid choice")
            continue
        if cho == 1:
            edit_note(note,main_list)
        elif cho == 2:
            #delete_note(note,items,main_list)
            x = delete_note(note , items , main_list)
            if(x==999):
                continue
            else:
                break
        elif cho == 3:
            break
        else:
            print("bro!, you sure? <invalid choice>")

#--------------------------note functions----------------------
#add note
def add_note(items , main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        title = input("Enter note title (or back): ")
        if not title.strip():
            print("note title cannot be empty")
            continue
        elif(title=="back"):
            break
        else:
            i=0
            for item in items:
                if (isinstance(item , Note) and item.title == title):
                    print("\nthis todo already exists.\n")
                    i = 1
                    break
            if(i==1):
                continue
            else:
                print("nice")
        content = input("So, Enter Note Content: ")
        note = Note(title , content)
        items.append(note)
        save_data(main_list)

#select note
def select_note(items):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("\033[0m")
        print("\033[1;36m")
        print("select Note".center(0))
        print("\033[0m")
        notes = []
        for item in items:
            if isinstance(item , Note):
                notes.append(item)
        if not notes:
            print("No notes found")
            break
        for cnt,note in enumerate(notes,start=1):
            print(f"{cnt}.{note.title}")
        print(f"{cnt+1}.back")
        try:
            choice = int(input("\n:>>: "))
        except ValueError:
            print("Invalid choice.")
            continue
        if(1 <= choice <= len(notes)):
            return(notes[choice-1])
        elif(choice == cnt+1):
            break
        print("Invalid choice")
        continue
    
# open note
def open_note(note):
    print("\033[1;32m")
    print("------------------------------".center(0))
    print(f"{note.title}")
    print("\033[0m")
    print(note.content)

#chek note item 
def check_item_note(n_title, main_list):
    i = 0 
    for item in main_list:
        if(isinstance(item , Note) and item.title == n_title):
            print("\nthis note title altedy exists.")
            i = 1
            return(i)
    return(i)

#edit note
def edit_note(note,main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("Edit note")
        print("\033[0m")
        print(f"\nTitle: {note.title}")
        print(f"content:\n{note.content}")
        try:
            cho = int(input("\n1.edit title\n2.edit content\n3.edit title & content\n99.Back\n-> "))
        except:
            print("Invalid choice")
            continue
        if(cho==1):
            n_title=input("\nEnter new title:")
            if not n_title.strip():
                print("Title cannot be empty.")
                again = input("Try again? (y/n): ")
                if(again == "n"):
                    break
                elif(again == "y"):
                    continue
                else:
                    print("oh god, live me bro\n")
                    continue  
            x = check_item_note(n_title , main_list)
            if(x==1):
                continue
            else:
                print("nice")
            note.title = n_title
            save_data(main_list)
            print("\nNote update successfully")
        elif(cho==2):
            n_content = input("\nEnter new content:")
            if not n_content.strip():
                sure = input("you sure? (y/n): ")
                if(sure == "n"):
                    benana= input("try again ? (y/n(back)): ")
                    if(benana == "y"):
                        continue
                    elif(benana == "n"):
                        break
                    else:
                        print("this life, is god")
                        continue
                elif(sure == "y"):
                    note.content = n_content
                    save_data(main_list)
                    continue
                else:
                    print("ha ha ha ha ha")
                    continue
            note.content = n_content
            save_data(main_list)
            print("\nNote update successfully")
            continue
        elif(cho==3):     
            n_title=input("\nEnter new title: ")
            if not n_title.strip():
                print("Title cannot be empty.")
                again = input("Try again? (y/n): ")
                if(again == "n"):
                    break
                elif(again == "y"):
                    continue
                else:
                    print("oh god, live me bro\n")
                    continue
            x = check_item_note(n_title , main_list)
            if(x==1):
                continue
            else:
                print("nice")

            n_content = input("\nEnter new content: ")
            if not n_content.strip():
                benana = input("content is empty, no problem? ( y(it's a problem)/ n(no problem) ): ")
                if(benana == "n"):
                    note.title = n_title
                    note.content = n_content
                    continue
                elif(benana == "y"):
                    n_content = input("enter new content: ") 
                    note.title = n_title
                    note.content = n_content
                    continue 
                else:
                    print(" :| :| :| :| :| :| :| :| :|") 
                    continue 
            note.title = n_title
            note.content = n_content        
            save_data(main_list)
            print("\nNote update successfully")
            continue
        elif(cho==99):
            break
        else:
            print("oh men, you sure?")

#delete note
def delete_note(note , items , main_list):
    print(f"Note: {note.title}")
    cho = input("are you sure you want to selete this note? (y/n): ")
    if(cho.lower() !="y"):
        return
    items.remove(note)
    save_data(main_list)
    print("item(Note) delete successfully")
    return(998)
#-----------------------note&group&todo function------------------------
# add new todo&note&group in main
def add_new_TNG(main_list):
    while True:
        print("\033[1;32m")
        print("------------------------------".center(0))
        print("add new todo&note&group".center(0))
        print("\033[0m")
        display(main_list)
        print("\n1. Add Todo \n2. Add Group \n3. Add Note \n4.Back")
        try:
            choice = int(input("Chpice: "))
        except ValueError:
                print("Invalid Choice.")
                continue  
        if(choice == 1):
            title_T = input("Entr title name: ")
            if not title_T.strip():
                print("Title cannot be empty.")
                again = input("Try again? (y/n): ")
                if(again == "n"):
                    break
                elif(again == "y"):
                    continue
                else:
                    print("oh god, live me bro\n")
                    continue
            else:  
                i=0  
                for item in main_list:
                    if(isinstance(item, Todo) and item.title == title_T):
                        print("\nthis todo already exists.\n")
                        i = 1
                        break
                if(i==1):
                    continue

            todo = Todo(title_T)
            main_list.append(todo)
            save_data(main_list)
        elif(choice == 2):
            name = input("Enter name group: ")
            if not name.strip():
                print("name cannot be empty.")
                again = input("Try again? (y/n): ")
                if(again == "n"):
                    break
                elif(again == "y"):
                    continue
                else:
                    print("oh god, live me bro\n")
                    continue
            else:
                i=0
                for item in main_list:
                    if(isinstance(item,Group) and item.name == name):
                        print("\nthis group already exists.\n")
                        i=1
                        break
                if(i==1):
                    continue   
            group = Group(name)
            main_list.append(group)
            save_data(main_list)
        elif(choice == 3):
            title_N = input("Enter title name: ")
            if not title_N.strip():
                print("Title cannot be empty.")
                again = input("Try again? (y/n): ")
                if(again == "n"):
                    break
                elif(again == "y"):
                    continue
                else:
                    print("oh god, live me bro\n")
                    continue
            else:
                i = 0
                for item in main_list:
                    if(isinstance(item, Note) and item.title == title_N):
                        print("\nthis note already exists.\n")
                        i = 1
                if(i == 1):
                    continue                
            content = input("Enter the content: ")
            note = Note(title_N , content)
            main_list.append(note)
            save_data(main_list)
        elif(choice == 4):
            break
        else:
            print("Invslid Choice.")
            continue
#-----------------------------------------
#Esfandiar719