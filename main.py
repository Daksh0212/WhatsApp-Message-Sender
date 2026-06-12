import pywhatkit
import datetime
from google import genai
import sounddevice as sd
import soundfile as sf
import numpy as np
import whisper
import os
from pynput import keyboard

client = genai.Client(api_key="AQ.Ab8RN6Kv_osa0Me-U2SmWsqcIxZutyYXh5CQUrVsf6D5QmL9aA")
chat = client.chats.create(model="gemini-3.1-flash-lite")

model = whisper.load_model("base")

# Commands on how to use it:
# # pywhatkit.sendwhatmsg(phone_no, message, time_hour, time_min, wait_time=20, tab_close=False, close_time=3)

# pywhatkit.sendwhatmsg_instantly(phone_no, message, wait_time=15, tab_close=False, close_time=3)

# pywhatkit.sendwhatmsg_to_group(group_id, message, time_hour, time_min, wait_time=20, tab_close=False, close_time=3)

# pywhatkit.sendwhatmsg_to_group_instantly(group_id, message, wait_time=15, tab_close=False, close_time=3)

# pywhatkit.sendwhats_image(receiver, img_path, caption="", wait_time=15, tab_close=False, close_time=3)

# pywhatkit.showHistory()


# All Initializers
# phone_nums = ["+919056582047", "+919056582047"]
# name_phone_num = {"Daksh" : "+919056582047"}
templates = {"purchase" : "You should definitely purchase this",
             "good morning" : "Good morning to you",
             "birthday" : "Happy Birthday to you", 
             "reminder" : "You should definitely know this"}



def speech_to_text_func():
    sample_rate = 16000
    audio_chunks = []

    while True:
        recieve = str(input("\npress enter to record: "))
        if recieve=="":
            break
        else:
            print("press 'Enter' key only! Try Again\n")

    def callback(indata, frames, time, status):
        audio_chunks.append(indata.copy())


    with sd.InputStream(samplerate=sample_rate, channels=1, callback=callback):
        while True:
            check = str(input("Recording is being started, press 'Enter' key again to stop:\n\n\n"))
            if check=="":
                break
            else:
                print("only 'Enter' key. Try Again!\n")

    audio_final = np.concatenate(audio_chunks, axis=0)
    
    peak = np.max(np.abs(audio_final))
    if peak > 0:
        audio_final = audio_final / peak

    sf.write("audio.wav", audio_final, sample_rate)

    result = model.transcribe("audio.wav")
    os.remove("audio.wav")
    print(result["text"])
    return result["text"]






# Initial Message
while True:
    check_msg = int(input("Custom message (press 1) or from the Templates (press 2) ? or talk to AI (press 3):  "))
    print("\n")

    speech_to_text = int(input("Do you want normal keyboard (press 1) or speech to text (press 2): "))

    if check_msg==1:
        if speech_to_text==2:
            while True:
                message = speech_to_text_func()
                
                check_stt = input("\nIf satisfied (press 1), if you want to edit (press 2): ")

                if check_stt==1:
                    break
                else:
                    message = str(input("Copy the text above and paste and Enter the message here so you can edit here: \n"))
                    break
            
        message = str(input("Enter the message here: \n"))
        break

    elif check_msg==2:
        print("You have the following options, type them as it is:\n")
        count = 1
        for temp in templates:
            print(str(count) + ".  " + temp)
            count+=1

        while True:
            msg_inp = str(input("\nChoice: "))
            msg_inp = msg_inp.lower()
            if msg_inp in templates:
                message = templates[msg_inp]
                break
            else:
                print("Try Again, Wrong Input")
            

        break

    elif check_msg==3:
        print("You are now talking to the AI. Type 'quit'or 'leave' to exit the chatbot !")

        
        while True:

            if speech_to_text==2:
                stop_stt = input("Press 's' to stop, otherwise press any 'key' to continue: ")
                if stop_stt=="s":
                    break
                msg = speech_to_text_func()
            else:
                msg = str(input("You're text here: "))

            if msg.lower().strip()=="quit." or msg.lower().strip()=="leave." or msg.lower().strip()=="quit" or msg.lower().strip()=="leave":
                print("Yo whats going on?")
                break

            print("\n\n")
            response = chat.send_message_stream(msg)
            for chunk in response:
                print(chunk.text, end="")
            print("\n\n\n")

        message = str(input("\n\nCopy-Paste the final Message after talking to your chatbot:\n"))
        break


    else:
        print("Try Again! Wrong Input")

# print(message)


while True:
    print("\n\nAre you sure you want to send this message:\n\n")
    print(message)
    check = str(input("\n\nType (y/n): "))

    if check.lower()=="y":
        print("\nSending...")
        break
    elif check.lower()=="n":
        print("\nThen write the message again")
        message = str(input("Type out the new message below:\n\n"))
    else:
        print("Wrong Input. Try Again!")




# To send the WhatsApp Message
file_sent = open("messages_sent.txt", "a")

# From a Normal List in Python
# for num in phone_nums:
#     pywhatkit.sendwhatmsg_instantly(num, message, tab_close=True)
#     time = str(datetime.datetime.now())

#     file.write("[" + time[0:10] + "]" + " [" + time[11:19] + "]\n")
#     file.write(message + "\n\n")


# for name, num in name_phone_num.items():
#     pywhatkit.sendwhatmsg_instantly(num, str(message + "\nThis is for " + name), tab_close=True)
#     file.write("[" + time[0:10] + "]" + " [" + time[11:19] + "]\n")
#     file.write(message + "\nThis is for " + name + "\n\n")


# From CSV/txt file in Python
file = open("contacts.txt", "r")
for line in file:
    pywhatkit.sendwhatmsg_instantly(line.strip(), message, tab_close=True)
        
    time = str(datetime.datetime.now())
    file_sent.write("[" + time[0:10] + "]" + " [" + time[11:19] + "]" + " [" + line.strip() + "]\n")
    file_sent.write(message + "\n\n")
file.close()

file = open("name_contacts.txt", "r")
for line in file:
    name_num_list = line.strip().split(", ")
    pywhatkit.sendwhatmsg_instantly(name_num_list[1], str(message + "\nThis is for " + name_num_list[0]), tab_close=True)
    file_sent.write("[" + time[0:10] + "]" + " [" + time[11:19] + "]" + " [" + name_num_list[1] + "]" + " [" + name_num_list[0] + "]\n")
    file_sent.write(message + "\nThis is for " + name_num_list[0] + "\n\n")


file_sent.close()

print("\nSent ! All Work Done !")