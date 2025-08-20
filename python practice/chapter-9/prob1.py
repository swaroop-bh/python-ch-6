f = open("file_write.txt")
con = f.read()
enter= input("Enter a string to search: ")
if ("swaroop"in enter):
    print("Found")

else:
    print("Not Found")
f.close()