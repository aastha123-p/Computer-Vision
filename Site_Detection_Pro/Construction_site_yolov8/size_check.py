'''what this code is doing?
lables folder contains .txt files that tell YOLO, which obj are present in the image and where they are located. This code counts how many objects of each class are present in the dataset by reading the .txt files in the labels folder. It prints out the total number of files, the number of .txt label files, and the count of objects for each class. If no annotations are found, it will notify the user.
this code reads those .txt files and counts how many objects of each class are present in the dataset. It prints out the total number of files, the number of .txt label files, and the count of objects for each class. If no annotations are found, it will notify the user.


IMPORT LIBRARIES 
import os -> helps python to work with folders and files
from collections import Counter -> helps to count the number of objects in each class

ex: os.listdir() -> lists all files in a folder
ex: Counter() -> counts the number of occurrences of each class in the dataset

'''











import os
from collections import Counter

# CHANGE THIS to the folder that contains images and labels
dataset_path = r"C:\Users\Desktop\Computer-Vision\Site_Detection_Pro\Construction_site_yolov8\train"

labels_path = os.path.join(dataset_path, "labels")

print("Dataset path:", dataset_path)
print("Labels path:", labels_path)
'''this is simply for checking that the paths are correct and the labels folder exists. If the labels folder does not exist, it will print an error message and exit the program.'''

# Check if labels folder exists
if not os.path.exists(labels_path):
    print("❌ Labels folder NOT found!")
    print("Check your dataset path.")
    exit()

# Get all files
'''get everything inside labels folder and store it in a list called files. Then print the total number of files in the labels folder.'''
files = os.listdir(labels_path)

print("Total files in labels folder:", len(files))

# Find txt files
'''find all .txt files in the labels folder and store them in a list called label_files. Then print the number of .txt label files.'''
label_files = [
    file for file in files
    if file.lower().endswith(".txt")
]

print("TXT label files:", len(label_files))

# Count classes
#create a Counter object to count the number of objects in each class. Then loop through each .txt file in the labels folder, read the contents of the file, and count the number of objects for each class. Finally, print out the count of objects for each class. If no annotations are found, it will notify the user.
class_counts = Counter()

for file in label_files:
    #create complete file path 
    #lables_path + file name
    file_path = os.path.join(labels_path, file)
    #open the file and read its contents
    with open(file_path, "r") as f:
        #read each line in the file
        #so line 1 object 1, line 2 object 2, etc
        for line in f:
            #remove unnecessary whitespace from the line
            line = line.strip()
            #skip empty lines
            if not line:
                continue
            #Split the line
            #0 0.512345 0.678901 0.123456 0.234567 to ['0', '0.512345', '0.678901', '0.123456', '0.234567']
            parts = line.split()
            #print what python found
            print("Reading:", file, "→", parts)
            #check if the line has at least 5 parts (class_id, x_center, y_center, width, height)
            if len(parts) >= 5:
                #get the class_id
                class_id = int(parts[0])
                #count the class_id
                class_counts[class_id] += 1

# Print results
print("\n==============================")
print("OBJECTS PER CLASS")
print("==============================")
#check if any classes were found
if len(class_counts) == 0:

    print("❌ No YOLO annotations were found.")
#OTHERWISE, print the count of objects for each class
else:

    for class_id, count in sorted(class_counts.items()):

        print(
            f"Class {class_id}: {count} objects"
        )