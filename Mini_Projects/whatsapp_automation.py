import pyautogui as py
import time

print("WhatsApp Automation Started")

time.sleep(3)
py.press("win")
time.sleep(1)
py.write("WhatsApp")
time.sleep(2)
py.press("enter")

time.sleep(2)

py.hotkey("ctrl", "f")
time.sleep(2)

py.write("Sundar")
time.sleep(1)
py.press("enter")

time.sleep(1)
py.press("enter")

message = "Hello, Sundar how are you...."
py.write(message)
time.sleep(2)
py.press("enter")

print("Whatsapp Automation Completed Sucessfully")
