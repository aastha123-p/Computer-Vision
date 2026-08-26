#CODE to CREATE  70/20/10 split of dataset into train, val, and test folders
#os -> helps python to work with folders and files
#random -> helps to randomly shuffle the dataset
#shutil -> helps to copy files from one folder to another
import os
import random
import shutil

SOURCE_IMAGES = r"C:\Users\Desktop\Computer-Vision\Site_Detection_Pro\Construction_site_yolov8\images"
SOURCE_LABELS = r"C:\Users\Desktop\Computer-Vision\Site_Detection_Pro\Construction_site_yolov8\labels"

#define the destination folders for train, val, and test splits
OUTPUT_DATASET = r"C:\Users\Desktop\Computer-Vision\Site_Detection_Pro\Construction_site_yolov8\dataset_split"
#Define the split percentages for train, val, and test splits
TRAIN_SPLIT = 0.70
VAL_SPLIT = 0.20
TEST_SPLIT = 0.10

#set random seed for reproducibility
random.seed(42)

#check whether percentages equal 100%
if TRAIN_SPLIT + VAL_SPLIT + TEST_SPLIT != 1.0:
    raise ValueError("Train, validation, and test splits must sum to 1.0")  

#create the folders 
#if split = "train",python creates:dataset_split/train/images and dataset_split/train/labels
#same for val and test
for split in ["train", "val", "test"]:
    os.makedirs(os.path.join(OUTPUT_DATASET, split, "images"), exist_ok=True)
    os.makedirs(os.path.join(OUTPUT_DATASET, split, "labels"), exist_ok=True)

#define img format extensions to look for
IMG_EXTENSIONS = [".jpg", ".jpeg", ".png", ".bmp", "webp",]

#get all image files from the source images folder
#this looks for files with the extensions defined in IMG_EXTENSIONS and stores them in a list called images 
images = [
    file for file in os.listdir(SOURCE_IMAGES)
    if os.path.splitext(file)[1].lower() in IMG_EXTENSIONS
]

#print total imgs
print("Total images:",len(images))

#shuffle the imgs
random.shuffle(images)

#get total number of imgs
total = len(images)

#calculate training images
train_count = int(total*TRAIN_SPLIT)
#calculate validation imgs
val_count = int(total*VAL_SPLIT)

#select training imgs 
train_images = images[:train_count]  #first 700 imgs after shuffling
#select validation imgs 
val_images = images[:val_count]  # next 200 imgs after selection 700 of training 
#select test imgs 
test_images = images[train_count+val_count:] #take evevrything reamining after train and validation 

#print the split 
print("\nSplit:")
print("Train:",len(train_images))
print("val:",len(val_images))
print("test:",len(test_images))

#create the copy function 
#in this func we are telling python that whenever i give you a list of images and a slpit name, copy those images and their lables to the correct folders 
'''for ex 
copy_dataset(train_images,"train")
copy the training images in to the train folders '''
def copy_dataset(images_list,split):
    #loop through each imgs 
    #suppose:
    '''
    images_list = [
    "image001.jpg"
    "image002.jpg"
    "image003.jpg"
    ]
    the loop proccess one by one 
    '''
    for images_file in images_list:
        #find the original image 
        image_source = os.path.join(
            SOURCE_IMAGES,
            images_file
        )
        image_destination = os.path.join(
            OUTPUT_DATASET,
            split,
            images_file
        )

        #get the image name without extension 
        image_name = os.path.splitext(images_file)[0]
        #create lable file name 
        label_file = image_name + ".txt"
        #find the original label
        label_source = os.path.join(
            SOURCE_LABELS,
            label_file
        )

        #create label destination 
        label_destination = os.path.join(
            OUTPUT_DATASET,
            "labels",
            split,
            label_file
        )

        #check whether the label exists 
        if not os.path.exists(label_source):
            print(f"WARNING: Misssing label for {images_file}")

            continue

        #copy the image 
        shutil.copy2(
            image_source,
            image_destination
        )
        #copy the label
        shutil.copy2(
            label_source,
            label_destination
        )
#copy data 
#run func for training 
copy_dataset(
    train_images,
    "train"
)
'''take all the images selected for training and copy them into the train folders '''

#run it for validation 
copy_dataset(
    val_images,
    "val"
)

#run it for testing 
copy_dataset(
    test_images,
    "test"
)

# final message 
print("\n Dataset split completed!")