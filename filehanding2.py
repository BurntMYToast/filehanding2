file_read = open(r"C:\Users\Admin\Downloads\Prime.txt", "r")
print("File in Read Mode -")
print(file_read.read())
file_read.close()

file_write = open(r"C:\Users\Admin\Downloads\Prime.txt", "w")
file_write.write("File in write mode .....")
file_write.write("Hi! im VinePrime as in (Liam Sanchez) Im 9 years old")
file_write.close()

file_append = open(r"C:\Users\Admin\Downloads\Prime.txt", "a")
file_append.write("\nFile in append mode .....")
file_append.write("\nI love coding and creating new things!")
file_append.close()
