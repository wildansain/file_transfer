# ==========================================
# client.py
# File Transfer Client
# ==========================================

import socket
import json
import os
import threading

import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox

from config import PORT, BUFFER_SIZE
from utils import format_size


class FileTransferGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("File Transfer Client")
        self.root.geometry("500x300")
        self.root.resizable(False, False)

        self.file_path = ""

        self.create_widgets()

    def create_widgets(self):

        # =============================
        # Server IP
        # =============================

        tk.Label(
            self.root,
            text="Server IP"
        ).pack(pady=(20, 0))

        self.ip_entry = tk.Entry(self.root, width=30)

        self.ip_entry.insert(0, "127.0.0.1")

        self.ip_entry.pack()

        # =============================
        # File
        # =============================

        tk.Label(
            self.root,
            text="File"
        ).pack(pady=(15, 0))

        self.file_label = tk.Label(
            self.root,
            text="Belum memilih file"
        )

        self.file_label.pack()

        # =============================

        tk.Button(

            self.root,

            text="Browse File",

            command=self.choose_file,

            width=20

        ).pack(pady=10)

        # =============================

        self.progress = ttk.Progressbar(

            self.root,

            orient="horizontal",

            mode="determinate",

            length=350

        )

        self.progress.pack()

        # =============================

        self.percent_label = tk.Label(

            self.root,

            text="0 %"

        )

        self.percent_label.pack()

        # =============================

        self.status = tk.Label(

            self.root,

            text="Siap"

        )

        self.status.pack(pady=10)

        # =============================

        self.send_button = tk.Button(

            self.root,

            text="Kirim File",

            command=self.start_send,

            width=20,

            bg="green",

            fg="white"

        )

        self.send_button.pack()

    # =========================================

    def choose_file(self):

        filename = filedialog.askopenfilename()

        if filename:

            self.file_path = filename

            size = os.path.getsize(filename)

            self.file_label.config(

                text=f"{os.path.basename(filename)} ({format_size(size)})"

            )

    # =========================================

    def start_send(self):

        if self.file_path == "":

            messagebox.showwarning(

                "Peringatan",

                "Silakan pilih file."

            )

            return

        threading.Thread(

            target=self.send_file,

            daemon=True

        ).start()

    # =========================================

    def send_file(self):

        try:

            host = self.ip_entry.get()

            sock = socket.socket(

                socket.AF_INET,

                socket.SOCK_STREAM

            )

            self.status.config(

                text="Menghubungkan..."

            )

            sock.connect((host, PORT))

            filename = os.path.basename(self.file_path)

            filesize = os.path.getsize(self.file_path)

            metadata = {

                "filename": filename,

                "filesize": filesize

            }

            sock.send(

                json.dumps(metadata).encode()

            )

            response = sock.recv(1024)

            if response != b"READY":

                raise Exception("Server tidak siap")

            self.status.config(

                text="Mengirim..."

            )

            sent = 0

            with open(self.file_path, "rb") as file:

                while True:

                    data = file.read(BUFFER_SIZE)

                    if not data:
                        break

                    sock.sendall(data)

                    sent += len(data)

                    percent = sent / filesize * 100

                    self.progress["value"] = percent

                    self.percent_label.config(

                        text=f"{percent:.2f}%"

                    )

                    self.root.update_idletasks()

            result = sock.recv(1024)

            if result == b"SUCCESS":

                self.status.config(

                    text="Transfer selesai"

                )

                messagebox.showinfo(

                    "Sukses",

                    "File berhasil dikirim."

                )

            sock.close()

        except Exception as e:

            messagebox.showerror(

                "Error",

                str(e)

            )

            self.status.config(

                text="Gagal"

            )


# ==========================================

root = tk.Tk()

app = FileTransferGUI(root)

root.mainloop()