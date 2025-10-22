import tkinter as tk
from tkinter import messagebox
import random
import time
import sys
import keyboard 
import pywinstyles
print("This is a fake scareware program for educational purposes only.  It does not download any real viruses or malware.  It only opens a bunch of windows.")

def makepopup():
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    root.attributes("-topmost", True)
    pywinstyles.change_header_color(root, "#FF0000") # Example color
    textbox = tk.Text(root, height=10, width=50, bg="red", fg="white")
    textbox.pack()
    textbox.insert(tk.END, "WARNING: Your device is infected with a virus!\n")
    textbox.insert(tk.END, "Immediate action is required to prevent data loss.\n")
    messagebox.showwarning("WARNING", "Your device has a virus, download antivirus here:")
    messagebox.showinfo("Download Link", "http://www.fake-antivirus-download.com")
    if answer := messagebox.askyesno("FINAL WARNING", "If you close this window, your device will be permanently damaged, do you want to download antivirus?"):
        pass
    else:
        sys.exit()
    messagebox.showinfo("Downloading antivirus.exe", "11e-10^100% remaining.")
    messagebox.askyesno("Download Complete!", "Download complete. Do you want to continue?")
    if answer:
        pass
    else:
        sys.exit()
    root.deiconify()  # Show the main window
    root.title("Virus Alert!")
    root.configure(bg="red")
    print("Press 'esc' to stop the fake scareware.")
    while True:
        x = random.randint(0, root.winfo_screenwidth() - 200)
        y = random.randint(0, root.winfo_screenheight() - 100)
        root.geometry(f"+{x}+{y}")
        root.update()
        time.sleep(0.1)
        newdo = tk.Tk()
        texty = tk.Text(newdo, height=10, width=50, bg="red", fg="white")
        texty.pack()
        texty.insert(tk.END, "WARNING: Your device is infected with a virus!\n")
        texty.insert(tk.END, "Immediate action is required to prevent data loss.\n")
        newdo.title("Virus Alert!")
        newdo.configure(bg="red")
        newdo.geometry(f"+{x}+{y}")
        newdo.attributes("-topmost", True)
        pywinstyles.change_header_color(newdo, "#FF0000") # Example color
        if keyboard.is_pressed('esc'):
            root.destroy()
        else:
            pass

if __name__ == "__main__":
    makepopup()