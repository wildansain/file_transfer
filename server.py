# ==========================================
# server.py
# File Transfer Server
# ==========================================

import socket
import os
import json
import time

from config import HOST, PORT, BUFFER_SIZE
from utils import ensure_folder, format_size

SAVE_FOLDER = "received"

ensure_folder(SAVE_FOLDER)


def receive_file(conn):

    # menerima metadata

    metadata = conn.recv(1024).decode()

    metadata = json.loads(metadata)

    filename = metadata["filename"]

    filesize = metadata["filesize"]

    save_path = os.path.join(SAVE_FOLDER, filename)

    print("=" * 50)
    print("Client terhubung")
    print("Nama File :", filename)
    print("Ukuran    :", format_size(filesize))
    print("=" * 50)

    conn.send(b"READY")

    received = 0

    start = time.time()

    with open(save_path, "wb") as file:

        while received < filesize:

            data = conn.recv(BUFFER_SIZE)

            if not data:
                break

            file.write(data)

            received += len(data)

            percent = received / filesize * 100

            print(
                f"\rMenerima : {percent:.2f}% ({format_size(received)})",
                end=""
            )

    finish = time.time()

    print()

    print("=" * 50)
    print("Transfer selesai")
    print("Disimpan :", save_path)
    print("Waktu    :", round(finish - start, 2), "detik")
    print("=" * 50)

    conn.send(b"SUCCESS")


def main():

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.bind((HOST, PORT))

    server.listen(5)

    print("=" * 50)
    print("FILE TRANSFER SERVER")
    print("=" * 50)
    print(f"Port : {PORT}")
    print("Menunggu client...")
    print("=" * 50)

    while True:

        conn, addr = server.accept()

        print()

        print("Client :", addr)

        try:

            receive_file(conn)

        except Exception as e:

            print("Error :", e)

        finally:

            conn.close()

            print("Koneksi ditutup\n")


if __name__ == "__main__":

    main()