from pathlib import Path
from datetime import datetime
p = None
log = Path("jarvislog.txt")
log.touch()

create_count = 0
write_count = 0
show_count = 0
exit_count = 0
clear_count = 0
rename_count = 0
delete_count = 0
state_count = 0
help_count = 0
load_count = 0  
comhist_count = 0


def logs(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with log.open("a") as f:
        f.write(f"{timestamp} {message}\n")
    print(f"{timestamp} {message}")

while True:
    com = input("Enter a command: ").strip().lower()
    
    if com == "create":
        name = input("Enter a filename: ")
        if name == "":
            print("Filename cannot be empty!")
        else:
            p = Path(name)
            p.touch()
            print(f"{name} created successfully.")
            logs(f"{name} created")
            create_count += 1

            
    elif com == "write":
        if p is None or not p.exists():
            print("File does not exist. Please create the file first.")
        else:
            content = input("Enter content to write: ")
            with p.open("a") as f:
                f.write(content + "\n")
            print("Content written successfully.")
            logs(f"Content written to {p.name}")
            write_count += 1
            
    elif com == "show":
        if p is None or not p.exists():
            print("File does not exist. Please create the file first.")
        else:
            content = p.read_text()
            if content == "":
                print("File is empty.")
            else:
                print(content)
            show_count += 1
                
    elif com == "clear":
        if p is None or not p.exists():
            print("File does not exist. Please create the file first.")
        else:
            p.write_text("")
            print("File cleared successfully.")
            logs(f"{p.name} cleared")
            clear_count += 1
            
    elif com == "rename":
        if p is None or not p.exists():
            print("File does not exist. Please create the file first.")
        else:
            old_name = p.name
            new_name = input("Enter new filename: ")
            if new_name == "":
                print("Filename cannot be empty!")
            else:
                p = p.rename(new_name)
                print(f"File renamed to '{new_name}' successfully.")
                logs(f"{old_name} renamed to {new_name}")
                rename_count += 1
                
    elif com == "delete":
        if p is None or not p.exists():
            print("File does not exist. Please create the file first!")
        else:
            ver = input("Are you sure you want to delete the file? (yes/no): ").strip().lower()
            if ver == "yes":
                deleted_name = p.name
                p.unlink()
                p = None
                print("File deleted successfully.")
                logs(f"{deleted_name} deleted")
                delete_count += 1
            elif ver == "no":
                print("Deletion cancelled.")
            else:
                print("Deletion cancelled.")
                
    elif com == "state":
        if p is None:
            print("No file created yet.")
        elif p.exists():
            print(f"File '{p.name}' exists.")
        state_count += 1

            
    elif com == "load":
        filename = input("Enter filename to load: ")
        if filename == "":
            print("Filename cannot be empty!")
        else:
            temp = Path(filename)
            if not temp.exists():
                print(f"File '{filename}' not found.")
            else:
                p = temp
                print(f"{filename} loaded successfully.")
                logs(f"{filename} loaded")
                load_count += 1
                
    elif com == "help":
        help_count += 1
        print("Available commands:")
        print("  create - Create a new file")
        print("  write  - Write content to the file")
        print("  show   - Display file contents")
        print("  clear  - Clear all content from the file")
        print("  rename - Rename the file")
        print("  delete - Delete the file")
        print("  state  - Check file status")
        print("  load   - Load an existing file")
        print("  help   - Show this message")
        print("  exit   - Exit the program")
        print("  comhist - Show command usage history")
        
    elif com == "exit":
        print("Goodbye!")
        exit_count += 1
        break
    elif com=="comhist":
        print(f"Command usage history:")
        print(f"  create: {create_count} times")
        print(f"  write: {write_count} times")
        print(f"  show: {show_count} times")
        print(f"  clear: {clear_count} times")
        print(f"  rename: {rename_count} times")
        print(f"  delete: {delete_count} times")
        print(f"  state: {state_count} times")
        print(f"  help: {help_count} times")
        print(f"  load: {load_count} times")
        print(f"  exit: {exit_count} times")
        comhist_count+= 1
        logs("command history viewed")
        
    elif com == "":
        print("Please enter a command!")
        
    else:
        print("Invalid command. Type 'help' to see available commands.")