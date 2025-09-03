import tkinter as tk
from tkinter import messagebox, filedialog, ttk
from yt_dlp import YoutubeDL
import os
import sys

if getattr(sys, 'frozen', False):
    ffmpeg_path = os.path.join(sys._MEIPASS, "ffmpeg", "bin", "ffmpeg.exe")
else:
    ffmpeg_path = os.path.join(os.getcwd(), "ffmpeg", "bin", "ffmpeg.exe")

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': '%(title)s.%(ext)s',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'wav',
        'preferredquality': '192',
    }],
    'ffmpeg_location': ffmpeg_path
}

download_path = os.getcwd() 

def escolher_pasta():
    global download_path
    pasta = filedialog.askdirectory()
    if pasta:
        download_path = pasta
        label_pasta.config(text=f"📂 Pasta: {download_path}")

def progresso(d):
    if d['status'] == 'downloading':
        total = d.get('total_bytes', 0)
        baixado = d.get('downloaded_bytes', 0)
        if total > 0:
            porcentagem = int(baixado * 100 / total)
            barra['value'] = porcentagem
            root.update_idletasks()
    elif d['status'] == 'finished':
        barra['value'] = 100
        root.update_idletasks()

def baixar():
    url = entrada.get()
    if not url.strip():
        messagebox.showwarning("⚠️ Atenção", "Cole um link do YouTube primeiro!")
        return
    
    try:
        opts = ydl_opts.copy()
        opts['outtmpl'] = os.path.join(download_path, '%(title)s.%(ext)s')
        opts['progress_hooks'] = [progresso]

        barra['value'] = 0
        with YoutubeDL(opts) as ydl:
            ydl.download([url])
        messagebox.showinfo("✅ Sucesso", f"Download concluído!\nSalvo em:\n{download_path}")
    except Exception as e:
        messagebox.showerror("❌ Erro", f"Ocorreu um erro:\n{str(e)}")

root = tk.Tk()
root.title("🎵 ArthNaWAV - Downloader do YouTube")
root.geometry("550x350")
root.config(bg="#1e1e2e")

titulo = tk.Label(root, text="ArthNaWAV", font=("Arial Black", 18), bg="#1e1e2e", fg="#00ff99")
titulo.pack(pady=15)

label = tk.Label(root, text="Cole o link do YouTube abaixo:", font=("Arial", 12), bg="#1e1e2e", fg="white")
label.pack(pady=5)

entrada = tk.Entry(root, width=60, font=("Arial", 11))
entrada.pack(pady=8, ipady=4)

botao_pasta = tk.Button(root, text="📂 Escolher Pasta", command=escolher_pasta,
                        bg="#3a86ff", fg="white", font=("Arial", 11), relief="flat", padx=10, pady=5)
botao_pasta.pack(pady=5)

label_pasta = tk.Label(root, text=f"Pasta: {download_path}", font=("Arial", 10), bg="#1e1e2e", fg="#cccccc")
label_pasta.pack(pady=5)

barra = ttk.Progressbar(root, length=400, mode='determinate')
barra.pack(pady=15)

botao = tk.Button(root, text="⬇️ Baixar com ArthNaWAV", command=baixar,
                  bg="#00ff99", fg="#1e1e2e", font=("Arial Black", 12), relief="flat", padx=15, pady=8)
botao.pack(pady=20)

root.mainloop()
