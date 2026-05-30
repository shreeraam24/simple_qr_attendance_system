from MyQR import myqr
import os
import base64
f=open('your_students_list_file.txt','r') # replace your file
lines = f.read().split("\n")
print (lines)
print ("Created Successfully!")
for i in range(0,len(lines)):
    data=lines[i].encode()
    name=base64.b64encode(data)
    version, level, qr_name = myqr.run(
    str(name),
    version = 1,
    level = 'H',
    picture = 'your_logo_for_background.jpg', # replace your file
    colorized = True,
    contrast = 1.0,
    brightness = 1.0,
    save_name = str(lines[i]+'.bmp'),
    save_dir = os.getcwd())