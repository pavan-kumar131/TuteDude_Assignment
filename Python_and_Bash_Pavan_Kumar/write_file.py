file = open("editing_file.txt" , "a")

text=input("Enter the the Text: ")

file.write(text + "\n")

file.close()

print("Data to the file is written successfully.")