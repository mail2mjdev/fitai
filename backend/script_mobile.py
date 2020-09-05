import cv2
import numpy as np
import glob
import random
import os
import os.path
from os import path
import sys

net = cv2.dnn.readNet("yolov3.weights","yolov3.cfg") # Original yolov3
#net = cv2.dnn.readNet("yolov3-tiny.weights","yolov3-tiny.cfg") #Tiny Yolo
classes = ["cell phone"]
with open("coco.names","r") as f:
    classes = [line.strip() for line in f.readlines()]
# Images path

#print(images_path)
def detect_dumbell_movement(files):
    #images_path = os.listdir('frames') # glob.glob(r"./frames/*.png")
    fp = open("fl.txt", 'a+')
    fp.write(files)
    fp.close()
    images_path = files.split(",")
    # f = open("test.txt", "a")
    # f.write("no")
    # f.close()
    layer_names = net.getLayerNames()
    output_layers = [layer_names[i[0] - 1] for i in net.getUnconnectedOutLayers()]
    colors = np.random.uniform(0, 255, size=(len(classes), 3))

    # Insert here the path of your images
    #random.shuffle(images_path)
    # loop through all the images
    imgcount=0
    resp = ""
    denom = 0
    avgx2 = 0
    avgx3 = 0
    avgy2 = 0
    avgy3 = 0
    for img_path in images_path:
        # Loading image
        #print(img_path)
        img = cv2.imread("./frames/"+img_path)
        imgcount+=1
        img = cv2.resize(img, None, fx=0.4, fy=0.4)
        height, width, channels = img.shape

        # Detecting objects
        blob = cv2.dnn.blobFromImage(img, 0.00392, (416, 416), (0, 0, 0), True, crop=False)

        net.setInput(blob)
        outs = net.forward(output_layers)

        # Showing informations on the screen
        class_ids = []
        confidences = []
        boxes = []
        for out in outs:
            for detection in out:
                scores = detection[5:]
                class_id = np.argmax(scores)
                confidence = scores[class_id]
                if confidence >= 0.2:
                    # Object detected
                    center_x = int(detection[0] * width)
                    center_y = int(detection[1] * height)
                    w = int(detection[2] * width)
                    h = int(detection[3] * height)

                    # Rectangle coordinates
                    x = int(center_x - w / 2)
                    y = int(center_y - h / 2)

                    boxes.append([x, y, w, h])
                    confidences.append(float(confidence))
                    class_ids.append(class_id)
        
        indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)
        avgx = 0
        avgy = 0
        font = cv2.FONT_HERSHEY_PLAIN
        for i in range(len(boxes)):
            denom=len(indexes)
            if i in indexes:
                x, y, w, h = boxes[i]
                label = str(classes[class_ids[i]])
                color = colors[class_ids[i]]
                cv2.rectangle(img, (x, y), (x + w, y + h), color, 2)
                cv2.putText(img, label, (x, y + 30), font, 3, color, 2)
                avgx+=x
                avgy+=y
        if(denom==0):
            avgx=0
            avgy=0
        else:
            avgx=avgx/denom
            avgy=avgy/denom
        if(imgcount==1):
            avgx1=avgx
            avgy1=avgy
            #print("avgx1=",avgx1,"avgy1=",avgy1)
            os.remove("./frames/"+img_path)
        elif(imgcount==2):
            avgx2=avgx
            avgy2=avgy
            #print("avgx2=",avgx2,"avgy2=",avgy2)
            os.remove("./frames/"+img_path)
        elif(imgcount==3):
            avgx3=avgx
            avgy3=avgy
            #print("avgx3=",avgx3,"avgy3=",avgy3)
            os.remove("./frames/"+img_path)
        avgxmov12=avgx1-avgx2
        avgxmov23=avgx2-avgx3
        avgxmov13=avgx1-avgx3
        avgymov12=avgy1-avgy2
        avgymov23=avgy2-avgy3
        avgymov13=avgy1-avgy3
        #print(avgxmov12,avgxmov23,avgxmov13,avgymov12,avgymov23,avgymov13)
        if(avgymov12==0 or avgymov23==0 or avgymov13==0 or avgxmov12==0 or avgxmov23==0 or avgxmov13==0):
            # if(path.exists("/home/sunil/Desktop/object detection/dumbell-objectdetect/output.txt")):
            #     os.remove("/home/sunil/Desktop/object detection/dumbell-objectdetect/output.txt")
            # f = open("output.txt", "a")
            # f.write("no")
            # f.close()
            resp = "no"
        else:
            # if(path.exists("/home/sunil/Desktop/object detection/dumbell-objectdetect/output.txt")):
            #     os.remove("/home/sunil/Desktop/object detection/dumbell-objectdetect/output.txt")
            # f = open("output.txt", "a")
            # f.write("yes")
            # f.close()
            #print("yes", end ="", sep="")
            resp = "yes"
        #cv2.imshow("Image", img)
        #key = cv2.waitKey(0)
    #cv2.destroyAllWindows()
    
    return resp
print(detect_dumbell_movement( sys.argv[1] ))