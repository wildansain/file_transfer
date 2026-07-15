# ==========================================
# utils.py
# Fungsi bantu
# ==========================================

import os


def format_size(size):
    """
    Mengubah byte menjadi KB, MB, atau GB.
    """

    if size < 1024:
        return f"{size} B"

    elif size < 1024 ** 2:
        return f"{size / 1024:.2f} KB"

    elif size < 1024 ** 3:
        return f"{size / (1024 ** 2):.2f} MB"

    else:
        return f"{size / (1024 ** 3):.2f} GB"


def ensure_folder(folder):
    """
    Membuat folder apabila belum ada.
    """

    if not os.path.exists(folder):
        os.makedirs(folder)