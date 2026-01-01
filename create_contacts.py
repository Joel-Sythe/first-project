import collections

add_find_delete = input("Type add/find/delete contact: ")


def actions(action):
    with open("contacts.txt", "r+") as contacts:
        add_find_delete = action
        while add_find_delete != "stop":
            contacts.seek(0)
            ac = contacts.readlines()
            print(ac)
            fname = input("first name: ")
            lname = input("last name: ")
            pnum = input("phone number: ")
            
            
            if action == "add":
                contacts.write("{}, {} {}\n".format(fname, lname, pnum))
                print("contact saved:", "{}, {} {}\n".format(fname, lname, pnum))
                
                
            elif action == "find":
                present = False
                for line in ac:
                    if line == "{}, {} {}\n".format(fname, lname, pnum):
                        print("found: {}, {} {}\n".format(fname, lname, pnum))
                        present = True
                        break
                if not present:
                    print("Invalid search entry")
                
            elif action == "delete":
                with open("contacts.txt", "w+"):
                    for line in ac:
                        if line.strip() == "{}, {} {}".format(fname, lname, pnum):
                            print("found: {}, {} {}".format(fname, lname, pnum))
                            ac.remove("{}, {} {}\n".format(fname, lname, pnum))
                            print("removed {}, {} {}".format(fname, lname, pnum))
            else:
                print("Invalid action")
            add_find_delete = input("Type add/find/delete/stop contact: ")
    

actions(add_find_delete)
