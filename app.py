# user input
name = input("Enter a file name : ")
try:
    # read a file
        
        with open(name, "r") as file:
            data = file.read()
     
    # write modified data      
        with open("output.txt","w") as file:
            file.write(data.upper())
except FileNotFoundError:
    print("file not found.")