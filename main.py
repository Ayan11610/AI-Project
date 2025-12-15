############################################# IMPORTING ################################################
import tkinter as tk ##GUI
from tkinter import ttk
from tkinter import messagebox as mess
import tkinter.simpledialog as tsd 
import cv2, os ##OpenCV for face recognition
import csv ##CSV for data handling
import numpy as np ##NumPy for numerical operations
from PIL import Image 
import pandas as pd ##Pandas for data manipulation
import datetime ##Datetime for date and time handling
import time ##Time for clock functionality

############################################# FUNCTIONS ################################################

def assure_path_exists(path): ##Function to create directory if it does not exist
    dir = os.path.dirname(path)
    if not os.path.exists(dir):
        os.makedirs(dir)

##################################################################################

def tick(): ##Function to update the clock
    time_string = time.strftime('%H:%M:%S')
    clock.config(text=time_string)
    clock.after(200, tick)

###################################################################################

def contact(): ##Function to show contact information window
    mess._show(title='Contact us', message="Please contact us on : 'bilal@gmail.com' ")

###################################################################################

def check_haarcascadefile(): ##Function to check if haarcascade file exists
    exists = os.path.isfile("haarcascade_frontalface_default.xml")
    if exists:
        pass
    else:
        mess._show(title='Some file missing', message='Please contact us for help')
        window.destroy()

###################################################################################

def save_pass(): ##Function to save the new password
    assure_path_exists("TrainingImageLabel/")
    exists1 = os.path.isfile("TrainingImageLabel\psd.txt")
    if exists1:
        tf = open("TrainingImageLabel\psd.txt", "r")
        key = tf.read()
    else:
        master.destroy()
        new_pas = tsd.askstring('Old Password not found', 'Please enter a new password below', show='*')
        if new_pas == None:
            mess._show(title='No Password Entered', message='Password not set!! Please try again')
        else:
            tf = open("TrainingImageLabel\psd.txt", "w")
            tf.write(new_pas)
            mess._show(title='Password Registered', message='New password was registered successfully!!')
            return
    op = (old.get()) ##op=old password
    newp = (new.get())
    nnewp = (nnew.get())
    if (op == key):
        if(newp == nnewp):
            txf = open("TrainingImageLabel\psd.txt", "w")
            txf.write(newp)
        else:
            mess._show(title='Error', message='Confirm new password again!!!')
            return
    else:
        mess._show(title='Wrong Password', message='Please enter correct old password.')
        return
    mess._show(title='Password Changed', message='Password changed successfully!!')
    master.destroy()

###################################################################################

def change_pass(): ##Function to create a window for changing password
    global master
    master = tk.Tk()
    master.geometry("400x160")
    master.resizable(False, False)
    master.title("Change Password")
    master.configure(background="#2A2A3D")
    lbl4 = tk.Label(master, text='    Enter Old Password', bg="#4B4B86", fg="white", font=('times', 12, ' bold '))
    lbl4.place(x=10, y=10)
    global old
    old = tk.Entry(master, width=25, fg="white", bg="#4B5EAA", relief='solid', font=('times', 12, ' bold '), show='*')
    old.place(x=180, y=10)
    lbl5 = tk.Label(master, text='   Enter New Password', bg='#2A2A3D', fg="white", font=('times', 12, ' bold '))
    lbl5.place(x=10, y=45)
    global new
    new = tk.Entry(master, width=25, fg="white", bg="#4B5EAA", relief='solid', font=('times', 12, ' bold '), show='*')
    new.place(x=180, y=45)
    lbl6 = tk.Label(master, text='Confirm New Password', bg='#2A2A3D', fg="white", font=('times', 12, ' bold '))
    lbl6.place(x=10, y=80)
    global nnew
    nnew = tk.Entry(master, width=25, fg="white", bg="#4B5EAA", relief='solid', font=('times', 12, ' bold '), show='*')
    nnew.place(x=180, y=80)
    cancel = tk.Button(master, text="Cancel", command=master.destroy, fg="white", bg="#8A4AF3", height=1, width=25, activebackground="#4B5EAA", font=('times', 10, ' bold '))
    cancel.place(x=200, y=120)
    save1 = tk.Button(master, text="Save", command=save_pass, fg="white", bg="#4CAF50", height=1, width=25, activebackground="#4B5EAA", font=('times', 10, ' bold '))
    save1.place(x=10, y=120)
    master.mainloop()

#####################################################################################

def psw(): ##Function to check password and call TrainImages function & save student data 
    assure_path_exists("TrainingImageLabel/")
    exists1 = os.path.isfile("TrainingImageLabel\psd.txt")
    if exists1:
        tf = open("TrainingImageLabel\psd.txt", "r")
        key = tf.read()
    else:
        new_pas = tsd.askstring('Old Password not found', 'Please enter a new password below', show='*')
        if new_pas == None:
            mess._show(title='No Password Entered', message='Password not set!! Please try again')
        else:
            tf = open("TrainingImageLabel\psd.txt", "w")
            tf.write(new_pas)
            mess._show(title='Password Registered', message='New password was registered successfully!!')
            return
    password = tsd.askstring('Password', 'Enter Password', show='*')
    if (password == key):
        TrainImages()
    elif (password == None):
        pass
    else:
        mess._show(title='Wrong Password', message='You have entered wrong password')

######################################################################################

def clear():
    txt.delete(0, 'end')
    res = "1)Take Images  >>>  2)Save Profile"
    message1.configure(text=res)

def clear2():
    txt2.delete(0, 'end')
    res = "1)Take Images  >>>  2)Save Profile"
    message1.configure(text=res)

#######################################################################################
def TakeImages(): ##Function to take images from webcam and save them
    check_haarcascadefile()
    columns = ['SERIAL NO.', '', 'ID', '', 'NAME']
    assure_path_exists("StudentDetails/")
    assure_path_exists("TrainingImage/")
    serial = 0
    exists = os.path.isfile("StudentDetails\StudentDetails.csv")
    if exists:
        with open("StudentDetails\StudentDetails.csv", 'r') as csvFile1:
            reader1 = csv.reader(csvFile1)
            for l in reader1:
                serial = serial + 1
        serial = (serial // 2)
        csvFile1.close()
    else:
        with open("StudentDetails\StudentDetails.csv", 'a+') as csvFile1:
            writer = csv.writer(csvFile1)
            writer.writerow(columns)
            serial = 1
        csvFile1.close()
    Id = (txt.get())
    name = (txt2.get())
    if ((name.isalpha()) or (' ' in name)):
        try:
            cam = cv2.VideoCapture(0)
            if not cam.isOpened():
                mess._show(title='Camera Error', message='Could not open camera. Please check your webcam.')
                return
            harcascadePath = "haarcascade_frontalface_default.xml"
            detector = cv2.CascadeClassifier(harcascadePath)
            if detector.empty():
                mess._show(title='Cascade Error', message='Haarcascade file is corrupted or missing.')
                return
            sampleNum = 0
            while True:
                ret, img = cam.read()
                if not ret:
                    print("Failed to capture image")
                    break
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = detector.detectMultiScale(gray, 1.3, 5)
                for (x, y, w, h) in faces:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
                    sampleNum += 1
                    image_path = f"TrainingImage/{name}.{serial}.{Id}.{sampleNum}.jpg"
                    cv2.imwrite(image_path, gray[y:y + h, x:x + w])
                    print(f"Saved image: {image_path}")
                    cv2.imshow('Taking Images', img)
                if cv2.waitKey(100) & 0xFF == ord('q'):
                    break
                elif sampleNum >= 100: # Limit to 100 samples
                    break
            cam.release()
            cv2.destroyAllWindows()
            if sampleNum > 0:
                res = f"Images Taken for ID : {Id} (Total: {sampleNum})"
                row = [serial, '', Id, '', name]
                with open('StudentDetails\StudentDetails.csv', 'a+', newline='') as csvFile:
                    writer = csv.writer(csvFile)
                    writer.writerow(row)
                print(f"Saved student details: {row}")
                message1.configure(text=res)
            else:
                mess._show(title='No Images', message='No faces detected. Please try again.')
        except Exception as e:
            mess._show(title='Error', message=f'Failed to take images: {e}')
    else:
        if not name.isalpha():
            res = "Enter Correct name"
            message.configure(text=res)

########################################################################################

def TrainImages():  ##Function to train the images and save the model
    check_haarcascadefile()
    assure_path_exists("TrainingImageLabel/")
    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        harcascadePath = "haarcascade_frontalface_default.xml"
        detector = cv2.CascadeClassifier(harcascadePath)
        if detector.empty():
            mess._show(title='Cascade Error', message='Haarcascade file is corrupted or missing.')
            return
        faces, IDs = getImagesAndLabels("TrainingImage")
        if not faces or not IDs:
            mess._show(title='No Data', message='No images found in TrainingImage folder.')
            return
        recognizer.train(faces, np.array(IDs))
        recognizer.save("TrainingImageLabel/Trainner.yml")
        print("Training data saved to Trainner.yml")
        res = "Profile Saved Successfully"
        message1.configure(text=res)
        message.configure(text=f'Total Registrations till now: {len(IDs)}')
    except Exception as e:
        mess._show(title='Error', message=f'Failed to train images: {e}')

############################################################################################

def getImagesAndLabels(path):   ##Function to get images and labels from the TrainingImage folder
    imagePaths = [os.path.join(path, f) for f in os.listdir(path) if f.endswith('.jpg')]
    faces = []
    IDs = []
    for imagePath in imagePaths:
        try:
            pilImage = Image.open(imagePath).convert('L')
            imageNp = np.array(pilImage, 'uint8')
            ID = int(os.path.split(imagePath)[-1].split(".")[1])
            faces.append(imageNp)
            IDs.append(ID)
            print(f"Loaded image: {imagePath} with ID {ID}")
        except Exception as e:
            print(f"Error loading image {imagePath}: {e}")
    return faces, IDs

def exit_camera(cam):
    if cam is not None:
        cam.release()
    cv2.destroyAllWindows()
    print("Camera turned off and windows closed.")

########################################################################################

def TrackImages(): ##Function to track images and mark attendance
    check_haarcascadefile()
    assure_path_exists("Attendance/")
    assure_path_exists("StudentDetails/")
    
    for k in tv.get_children():
        tv.delete(k)
    
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    if not os.path.isfile("TrainingImageLabel/Trainner.yml"):
        mess._show(title='Data Missing', message='Please click on Save Profile to reset data!!')
        return
    
    try:
        recognizer.read("TrainingImageLabel/Trainner.yml")
    except Exception as e:
        mess._show(title='Error', message=f'Failed to load training data: {e}')
        return
    
    faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        mess._show(title='Camera Error', message='Could not open camera. Please check your webcam.')
        return
    
    font = cv2.FONT_HERSHEY_SIMPLEX
    col_names = ['Id', '', 'Name', '', 'Date', '', 'Time']
    
    if not os.path.isfile("StudentDetails/StudentDetails.csv"):
        mess._show(title='Details Missing', message='Students details are missing, please check!')
        cam.release()
        cv2.destroyAllWindows()
        return
    
    df = pd.read_csv("StudentDetails/StudentDetails.csv")
    attendance_list = []
    attended_ids = set()
    max_frames = 300
    
    print("Starting attendance capture... Press 'q' to stop.")
    for frame_count in range(max_frames):
        ret, frame = cam.read()
        if not ret:
            print("Failed to capture frame")
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = faceCascade.detectMultiScale(gray, 1.2, 5)
        
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (225, 0, 0), 2)
            serial, conf = recognizer.predict(gray[y:y + h, x:x + w])
            print(f"Frame {frame_count}: Detected - Serial={serial}, Confidence={conf}")
            if conf < 70:
                aa = df.loc[df['SERIAL NO.'] == serial]['NAME'].values
                ID = df.loc[df['SERIAL NO.'] == serial]['ID'].values
                ID_str = str(ID)[1:-1] if ID.size > 0 else 'Unknown'
                bb = str(aa)[2:-2] if aa.size > 0 else 'Unknown'
                if ID_str != 'Unknown' and ID_str not in attended_ids:
                    ts = time.time()
                    date = datetime.datetime.fromtimestamp(ts).strftime('%d-%m-%Y')
                    timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
                    attendance = [ID_str, '', bb, '', str(date), '', str(timeStamp)]
                    attendance_list.append(attendance)
                    attended_ids.add(ID_str)
                    print(f"Added attendance: {attendance}")
                    cv2.putText(frame, str(bb), (x, y + h), font, 1, (255, 255, 255), 2)
            else:
                cv2.putText(frame, "Unknown", (x, y + h), font, 1, (255, 255, 255), 2)
        
        cv2.imshow('Taking Attendance', frame)
        if cv2.waitKey(33) & 0xFF == ord('q'):
            print("Attendance capture stopped by user")
            break
    
    cam.release()
    cv2.destroyAllWindows()
    print(f"Final attendance list: {attendance_list}")
    
    if attendance_list:
        date = datetime.datetime.now().strftime('%d-%m-%Y')
        filename = f"Attendance/Attendance_{date}.csv"
        write_header = not os.path.isfile(filename)
        
        with open(filename, 'a+', newline='') as csvFile1:
            writer = csv.writer(csvFile1)
            if write_header: #file handling 
                writer.writerow(col_names)
            for attendance in attendance_list:
                writer.writerow(attendance)
                print(f"Saved to file: {attendance}")
        
        with open(filename, 'r') as csvFile1:
            reader1 = csv.reader(csvFile1)
            for i, lines in enumerate(reader1, 1):
                if i > 1 and i % 2 != 0:
                    iidd = str(lines[0]) + '   '
                    tv.insert('', 0, text=iidd, values=(str(lines[2]), str(lines[4]), str(lines[6])))
    
    print("Attendance saved. Click 'Take Attendance' again for more, or 'Quit' to exit.")

######################################## USED STUFFS ############################################

global key
key = ''

ts = time.time()
date = datetime.datetime.fromtimestamp(ts).strftime('%d-%m-%Y')
day, month, year = date.split("-")

mont = {'01': 'January',
        '02': 'February',
        '03': 'March',
        '04': 'April',
        '05': 'May',
        '06': 'June',
        '07': 'July',
        '08': 'August',
        '09': 'September',
        '10': 'October',
        '11': 'November',
        '12': 'December'
        }

######################################## GUI FRONT-END ###########################################

window = tk.Tk()
window.geometry("1280x720")
window.resizable(True, False) #
window.title("Attendance System")
window.configure(background='#2A2A3D')

frame1 = tk.Frame(window, bg="#4B5EAA")
frame1.place(relx=0.11, rely=0.17, relwidth=0.39, relheight=0.80)

frame2 = tk.Frame(window, bg="#4B5EAA")
frame2.place(relx=0.51, rely=0.17, relwidth=0.38, relheight=0.80)

message3 = tk.Label(window, text="Face Recognition Based Attendance System", fg="white", bg="#2A2A3D", width=55, height=1, font=('times', 29, ' bold '))
message3.place(x=10, y=10)

frame3 = tk.Frame(window, bg="#8A4AF3")
frame3.place(relx=0.52, rely=0.09, relwidth=0.09, relheight=0.07)

frame4 = tk.Frame(window, bg="#8A4AF3")
frame4.place(relx=0.36, rely=0.09, relwidth=0.16, relheight=0.07)

datef = tk.Label(frame4, text=day + "-" + mont[month] + "-" + year + "  |  ", fg="white", bg="#2A2A3D", width=55, height=1, font=('times', 22, ' bold '))
datef.pack(fill='both', expand=1)

clock = tk.Label(frame3, fg="white", bg="#2A2A3D", width=55, height=1, font=('times', 22, ' bold '))
clock.pack(fill='both', expand=1)
tick()

head2 = tk.Label(frame2, text="                       For New Registrations                       ", fg="white", bg="#6A4E9A", font=('times', 17, ' bold '))
head2.grid(row=0, column=0)

head1 = tk.Label(frame1, text="                       For Already Registered                       ", fg="white", bg="#6A4E9A", font=('times', 17, ' bold '))
head1.place(x=0, y=0)

lbl = tk.Label(frame2, text="Enter ID", width=20, height=1, fg="white", bg="#4B5EAA", font=('times', 17, ' bold '))
lbl.place(x=80, y=55)

txt = tk.Entry(frame2, width=32, fg="white", bg="#2A2A3F", font=('times', 15, ' bold '))
txt.place(x=30, y=88)

lbl2 = tk.Label(frame2, text="Enter Name", width=20, fg="white", bg="#4B5EAA", font=('times', 17, ' bold '))
lbl2.place(x=80, y=140)

txt2 = tk.Entry(frame2, width=32, fg="white", bg="#2A2A3D", font=('times', 15, ' bold '))
txt2.place(x=30, y=173)

message1 = tk.Label(frame2, text="1)Take Images  >>>  2)Save Profile", bg="#4B5EAA", fg="white", width=39, height=1, activebackground="#6A4E9A", font=('times', 15, ' bold '))
message1.place(x=7, y=230)

message = tk.Label(frame2, text="", bg="#4B5EAA", fg="white", width=39, height=1, activebackground="#6A4E9A", font=('times', 16, ' bold '))
message.place(x=7, y=450)

lbl3 = tk.Label(frame1, text="Attendance", width=20, fg="white", bg="#4B5EAA", height=1, font=('times', 17, ' bold '))
lbl3.place(x=100, y=115)


##################### MENUBAR #################################

menubar = tk.Menu(window, relief='ridge', bg="#2A2A3D", fg="white")
filemenu = tk.Menu(menubar, tearoff=0, bg="#4B5EAA", fg="white")
filemenu.add_command(label='Change Password', command=change_pass)
filemenu.add_command(label='Contact Us', command=contact)
filemenu.add_command(label='Exit', command=window.destroy)
menubar.add_cascade(label='Help', font=('times', 29, ' bold '), menu=filemenu)

################## TREEVIEW ATTENDANCE TABLE ####################

tv = ttk.Treeview(frame1, height=13, columns=('name', 'date', 'time'))
tv.column('#0', width=82)
tv.column('name', width=130)
tv.column('date', width=133)
tv.column('time', width=133)
tv.grid(row=2, column=0, padx=(0, 0), pady=(150, 0), columnspan=4)
tv.heading('#0', text='ID')
tv.heading('name', text='NAME')
tv.heading('date', text='DATE')
tv.heading('time', text='TIME')

###################### SCROLLBAR ################################

scroll = ttk.Scrollbar(frame1, orient='vertical', command=tv.yview)
scroll.grid(row=2, column=4, padx=(0, 100), pady=(150, 0), sticky='ns')
tv.configure(yscrollcommand=scroll.set)

###################### BUTTONS ##################################

clearButton = tk.Button(frame2, text="Clear", command=clear, fg="white", bg="#8A4AF3", width=11, activebackground="#4B5EAA", font=('times', 11, ' bold '))
clearButton.place(x=335, y=86)
clearButton2 = tk.Button(frame2, text="Clear", command=clear2, fg="white", bg="#8A4AF3", width=11, activebackground="#4B5EAA", font=('times', 11, ' bold '))
clearButton2.place(x=335, y=172)
takeImg = tk.Button(frame2, text="Take Images", command=TakeImages, fg="white", bg="#6A4E9A", width=34, height=1, activebackground="#4B5EAA", font=('times', 15, ' bold '))
takeImg.place(x=30, y=300)
trainImg = tk.Button(frame2, text="Save Profile", command=psw, fg="white", bg="#6A4E9A", width=34, height=1, activebackground="#4B5EAA", font=('times', 15, ' bold '))
trainImg.place(x=30, y=380)
trackImg = tk.Button(frame1, text="Take Attendance", command=TrackImages, fg="white", bg="#6A4E9A", width=35, height=1, activebackground="#4B5EAA", font=('times', 15, ' bold '))
trackImg.place(x=30, y=50)
quitWindow = tk.Button(frame1, text="Quit", command=window.destroy, fg="white", bg="#8A4AF3", width=35, height=1, activebackground="#4B5EAA", font=('times', 15, ' bold '))
quitWindow.place(x=30, y=450)

##################### END ######################################

window.configure(menu=menubar)
window.mainloop()