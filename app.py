import os

def create_file(filename):
    try:
        with open(filename,"x") as f:
            print(f' The filename {filename} has been created successfully')

    except FileNotFoundError:
        print(f"File name {filename} already exist")

    except:
        print("Something went wrong")            



def view_all_files():
    files=os.listdir()
    if not files:
        print("No files found")
    else:
        print("Files in directory")
        for file in files:
            print(file)

def delete_file(filename):  
    try:
        os.remove(filename)
        print(f"The file {filename} has been deleted successfully")
    except FileNotFoundError:
        print(f"The file {filename} does not exist")
    except:
        print("Something went wrong")   


def read_file(filename):
    try:
        with open(filename,"r") as f:
            content=f.read()
            print(content)      
    except FileNotFoundError:
        print(f"The file {filename} does not exist")            
    except:
        print("Something went wrong")       

def edit_file(filename):
    try:
        with open(filename,"a") as f:
            content=input("Enter the content to be added to the file: ")
            f.write(content)
            print(f"The content has been added to the file {filename} successfully")
    except FileNotFoundError:
        print(f"The file {filename} does not exist")            
    except:
        print("Something went wrong")

def main():
    while True:
        print("FILE MANAGEMENT SYSTEM")
        print("1. Create a file")
        print("2. View all files")  
        print("3. Delete a file")
        print("4. Read a file")
        print("5. Edit a file")
        print("6. Exit")    
        choice=int(input("Enter your choice(1 to 6): "))
        if choice ==1:
            filename=input("Enter the filename to be created:")
            create_file(filename)
        elif choice ==2:
            view_all_files()
        elif choice ==3:
            filename=input("Enter the filename to be deleted:")
            delete_file(filename)
        elif choice ==4:
            filename=input("Enter the filename to be read:")
            read_file(filename)
        elif choice ==5:
            filename=input("Enter the filename to be edited:")
            edit_file(filename)
        elif choice ==6:
            print("Exiting the program...")
            break   
        else:
            print("Invalid choice. Please enter a number between 1 and 6.") 
if __name__=="__main__":
    main()





