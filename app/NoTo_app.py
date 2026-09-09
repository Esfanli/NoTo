#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
from data import load_objects , save_data
from ui import group_menu,note_menu , select_group_app ,select_note,add_new_TNG , edit_item , toggle_todo , delete_item , display
#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
#------------------------------------------------------------
def main():
    main_list = load_objects()
    while True:
        print("\033[1;32m")
        print("__________________________________________________________".center(0))
        print("\033[1;36m")
        print("Main Menu".center(0))
        print("\033[0m")
        print("(Enter index number for choice)")
        print("\n0. display")
        print("1. open Group/Note")
        print("2. Add new ToDo/Group/NoTe")
        print("3. Edit item")
        print("4. Delete item ")
        print("5. Toggle ToDo")
        print("6. Exit")
        print("\033[1;32m")
        print("===========================================================".center(40))
        print("\033[0m")
        try:
            choice = int(input(":>> "))
        except ValueError:
            print("Invalid choice")
            continue
        if(choice == 0):
            print("\033[1;32m")
            print("------------------------------".center(0))
            print("loading...\nReady")
            print("\033[0m")
            display(main_list)
            continue
        elif(choice == 1):
            while True:
                print("\033[1;32m")
                print("------------------------------".center(0))
                print("loading...\nReady")
                print("\033[0m")
                print("\033[1;32m")
                print("------------------------------".center(0))
                print("\033[1;36m")
                print("select item".center(0))
                print("\033[0m")
                try:
                    cho = int(input("1.Group\n2.Note\n3.back\n:>> "))
                except ValueError:
                    print("\ninvalid choice")
                    continue
                if(cho == 1):
                    selected = select_group_app(main_list)
                    if(selected is not None):
                        group_menu(selected , main_list)
                elif(cho==2):
                    note = select_note(main_list)
                    if note is not None:
                        note_menu(note, main_list , main_list)
                elif(cho == 3):
                    break
                else:
                    print("OH GOD, you find bro?")
                    continue
        elif(choice == 2):
            print("\033[1;32m")
            print("------------------------------".center(0))
            print("loading...\nReady")
            print("\033[0m")
            add_new_TNG(main_list)
        elif(choice==3):
            print("\033[1;32m")
            print("------------------------------".center(0))
            print("loading...\nReady")
            print("\033[0m")
            edit_item(main_list,main_list)
        elif(choice == 4):
            print("\033[1;32m")
            print("------------------------------".center(0))
            print("loading...\nReady")
            print("\033[0m")
            delete_item(main_list,main_list)
        elif(choice == 5):
            print("\033[1;32m")
            print("------------------------------".center(0))
            print("loading...\nReady")
            print("\033[0m")
            toggle_todo(main_list , main_list)
        elif(choice == 6):
            break
        else:
            print("\nwhat doing bro????")
        
#============================main=============================
print("\033[1;32m")
print("===========================================================".center(40))
print("\033[36mNoTo\033[0m")
print("\33[030mPerssonal Task Manager\033[0m")

if(__name__ == "__main__"):
    main()

#Esfanli104
