# # with open("students.txt","r") as file:
# #     text = file.readlines() 
# #     print(text)
# # print("file closed")

# # with open("students.txt","r") as file:
# #     text = file.readlines()
# #     print(text)
# # print("file  closed")

# # with open("students.txt","r") as  file:
# #     text = file.readlines()
# #     print(text)

# # with open ("students.txt","r") as file:
# #     text =file.read(5)
# #     print(text)
# with open ("students.txt", "w+") as file:
#     print(file.read())
#     file.write("Danish") 
# # with open ("students.txt","r") as file:
# #     print(file.read())
#     # print(len(file.readlines()))
#     # print(len(file.read().split()))
#     # print(file.readlines()) 
#     # for line in file:
#     #     print(line.strip().title())
# print("file closed")


# import os 
# # os.remove("emploes.txt")
# if os.path.exists("emploes.txt"):
#     os.remove("employees.txt")
# else:
#     print("file does no exists")
####################################
####################################
#
# with open("students.txt") as file:
#     print(file.read())


##

# with open("C:\\Users\\hp\\Desktop\\python file\\hostelwork\\newfile.txt") as f:
#     print(f.read())

# with open("students.txt") as f:
#     print(f.read(5))

###
# with open("students.txt") as f:
#     print(f.readline())

####
# with open("students.txt") as f:
#     print(f.readlines())

#####
# with open("students.txt") as f:
#     for x in f:
#         print(x)

#######
# with open("students.txt","a") as f:
#     f.write("my name is awais majeed")
# with open("students.txt") as f :
#     print(f.read())

########
# with open("students.txt","w") as f:
#     f.write("i love my younger bro")
# with open("students.txt") as f:
#     print(f.read())

##########
# with open("myfile.txt","x") as f : 
# #   
# with open("myfile.txt") as f:
#     print(f.read())
############
# lines = ["first line\n","second line\n","third line\n"]
# with open("students.txt","w") as f:
#     print(f.writelines(lines))
##############
# import os
# os.remove("myfile.txt")
#################
# import os 
# if os.path.exists("myfile.txt"):
#     os.remove("myfile.txt")
# else:
#     print("This file does not exists")
#####
# import os 
# os.rmdir("myfolder")
#######
# with open("students.txt","r") as file:
#     lines = file.readlines() 
# line_number_to_update = 2
# if 0 <= line_number_to_update<len(lines):
#     lines[line_number_to_update] = "This is the update line.\n"
# else:
#     print("line number out of range.")
# with open("students.txt","w") as file:
#     print(file.writelines(lines))

############################
# with open("students.txt","w") as file:
#     print("Enter 5 student names:")
#     for i in range(5):
#         name = input(f"Student {i+1} ka naam:")
#         file.write(name + "\n")

#############################
# with open("students.txt", "r") as file:
#     lines = file.readlines() # Saari lines ko ek list mein le aao
#     for line in lines:
#         print(line.strip())
    
#     print(f"Total names: {len(lines)}") # len() lines ki tadad bata dega

#########
# # 1. File ko append ('a') mode mein kholna
# with open("students.txt", "a") as file:
#     print("2 mazeed students ke naam enter karen:")
    
#     # 2. 2 baar loop chalana
#     for i in range(2):
#         new_name = input(f"Naya Student {i+1}: ")
#         # File ke aakhir mein naam likhna
#         file.write(new_name + "\n")

# # 3. Success message
# print("\n✅ Naye naam kamyabi se purani list mein add ho gaye hain!")
############# task 111111 one

# with open("students.txt","w") as file :
#     print("Enter the five stdent name ")
#     for i in range(5):
#         name = input(f"Enter {i+1} name:")
#         file.write(name+ "\n")
# print("Enter the all data successfully")

############# task 222222 two
# with open("students.txt", "r") as file:
#     count = 0
#     for name in file:
#         print(name)
#         count += 1
# print("Total names:", count)


############# task 33333 three

# with open("students.txt","a") as file:
#     for i in range(2):
#         name = input("Enter the name :")
#         file.write(name + "\n")        
# print("the programme is finished")

############## task 44444 four

# numbers = []
# for i in range(5):
#     num = input("Enter a number: ")
#     numbers.append(num)
# with open("numbers.txt", "w") as file:
#     file.write(",".join(numbers))

# with open("numbers.txt", "r") as file:
#     data = file.read()
#     nums = data.split(",")

# total = 0
# for n in nums:
#     total += int(n)

# average = total / 5

# print("Sum =", total)
# print("Average =", average)


########################## task 5555555555

# with open("students.txt", "r") as file:
#     data = file.read()

# with open("students_backup.txt", "w") as backup:
#     backup.write(data)

# print("Data has been backed up successfully.")

######################### task 6666666666

# Step 1: Create file and write paragraph

# with open("story.txt", "w") as file:
#     file.write("this is my first text") 
# # Step 2: Read file content

# with open("story.txt", "r") as file:
#     data = file.read()

# # Count total words

# words = data.split()
# total_words = len(words)

# # Count total characters

# total_characters = len(data)

# # Count total lines

# lines = data.splitlines()
# total_lines = len(lines)

# # Print results

# print("Total Words:", total_words)
# print("Total Characters:", total_characters)
# print("Total Lines:", total_lines)























































# counting = data.split()
# total_words = len(counting)
# print(total_words)

# total_words = len(data)
# print(total_words)


# lines = data.splitlines()
# total_lines = len(lines)
# print(total_lines)








