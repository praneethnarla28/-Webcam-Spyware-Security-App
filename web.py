import tkinter as tk
from tkinter import messagebox, simpledialog
import webbrowser
import os
from datetime import datetime

class WebcamSecurityApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Webcam Spyware Security")
        self.password = None
        self.log_file = "activity_log.txt"

        # Interface Elements
        self.password_label = tk.Label(root, text="Enter Password:")
        self.password_entry = tk.Entry(root, show="*", width=30)
        self.set_password_button = tk.Button(root, text="Set Password", command=self.set_password)
        self.enable_button = tk.Button(root, text="Enable Camera", command=self.enable_camera, state=tk.DISABLED)
        self.disable_button = tk.Button(root, text="Disable Camera", command=self.disable_camera, state=tk.DISABLED)
        self.log_button = tk.Button(root, text="View Activity Log", command=self.view_log, state=tk.DISABLED)

        # Layout
        self.password_label.pack(pady=10)
        self.password_entry.pack(pady=10)
        self.set_password_button.pack(pady=10)
        self.enable_button.pack(pady=10)
        self.disable_button.pack(pady=10)
        self.log_button.pack(pady=10)

    def set_password(self):
        entered_password = self.password_entry.get()
        if 8 <= len(entered_password) <= 64:
            self.password = entered_password
            self.enable_button.config(state=tk.NORMAL)
            self.disable_button.config(state=tk.NORMAL)
            self.log_button.config(state=tk.NORMAL)
            messagebox.showinfo("Success", "Password set successfully!")
            self.log_action("Program Locked")
        else:
            messagebox.showwarning("Invalid Password", "Password must be 8 to 64 characters long.")

    def enable_camera(self):
        if self.verify_password():
            self.open_privacy_settings("allow")
            self.log_action("Camera Enabled")

    def disable_camera(self):
        if self.verify_password():
            self.open_privacy_settings("deny")
            self.log_action("Camera Disabled")

    def view_log(self):
        if self.verify_password():
            if os.path.exists(self.log_file):
                with open(self.log_file, "r") as file:
                    log_content = file.read()
                log_window = tk.Toplevel(self.root)
                log_window.title("Activity Log")
                log_text = tk.Text(log_window, wrap=tk.WORD, width=50, height=20)
                log_text.insert(tk.END, log_content)
                log_text.config(state=tk.DISABLED)
                log_text.pack(pady=10, padx=10)
            else:
                messagebox.showinfo("No Log", "No activity log found.")

    def verify_password(self):
        entered_password = simpledialog.askstring("Password Required", "Enter your password:", show="*")
        if entered_password == self.password:
            self.log_action("Program Unlocked")
            return True
        else:
            messagebox.showwarning("Incorrect Password", "The password you entered is incorrect.")
            return False

    def open_privacy_settings(self, action):
        # Open the Camera Privacy Settings in Windows
        webbrowser.open("ms-settings:privacy-webcam")
        messagebox.showinfo("Camera Settings", f"Please adjust your camera access settings to {'allow' if action == 'allow' else 'deny'} access.")

    def log_action(self, action):
        with open(self.log_file, "a") as file:
            file.write(f"{action} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

if __name__ == "__main__":
    root = tk.Tk()
    app = WebcamSecurityApp(root)
    root.mainloop()
