import cv2
import numpy as np
import pyzbar.pyzbar as pyzbar
import sys
import time
cap = cv2.VideoCapture(0)
fob=open('your_attendence_results_file.txt','w+') #your attendance will be saved here in this file
names=[]
def enterData(z):
    if z in names:
        pass
    else:
        names.append(z)
        z=''.join(str(z))
        fob.write(z+'\n')
    return names
print('Reading...')
def checkData(data):
    data=str(data)    
    if data in names:
        print('Already Present')
    else:
        print('\n'+str(len(names)+1)+'\n'+"Marked as present")
        enterData(data)
while True:
    _, frame = cap.read() 
    decodedObjects = pyzbar.decode(frame)
    for obj in decodedObjects:
        checkData(obj.data)
        time.sleep(1)
    cv2.imshow("Frame", frame)
    if cv2.waitKey(1)& 0xFF == ord('s'):
        cv2.destroyAllWindows()
        break
    
fob.close()
