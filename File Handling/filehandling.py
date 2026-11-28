#read
f = open("some_file.txt","r")
data = f.read(5) 
line1 = f.readline()
print(line1)
print(data)


#write
f = open("some_file.txt",'w')
f.write("Just write in the file")
f.close()

#append
f = open("some_file.txt",'a')
f.write("Just appended the file")


#Deleting a file
# import os
# os.remove("some_file.txt")

