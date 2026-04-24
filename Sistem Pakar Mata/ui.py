import tkinter as tk
from tkinter import ttk
from rules import rules
from cf_calculation import diagnosa_penyakit

pilihan = {
    "Tidak Pernah": 0,
    "Jarang": 0.3,
    "Sering": 0.6,
    "Sangat Sering": 1
}

BG = "#0b1220"
CARD = "#111827"
PRIMARY = "#2563eb"
TEXT = "#e5e7eb"
SUBTEXT = "#9ca3af"

def run_app():
    root = tk.Tk()
    root.title("Sistem Pakar")
    root.geometry("1100x700")
    root.configure(bg=BG)

    container = tk.Frame(root, bg=BG)
    container.pack(fill="both", expand=True)

    pages = {}

    def show(name):
        pages[name].tkraise()

    # ================= PAGE 1 =================
    page1 = tk.Frame(container, bg=BG)
    page1.place(relwidth=1, relheight=1)
    pages["form"] = page1

    # HEADER
    header = tk.Frame(page1, bg=PRIMARY, height=80)
    header.pack(fill="x")

    tk.Label(header, text="👁 Sistem Pakar", bg=PRIMARY, fg="white",
             font=("Helvetica", 16, "bold")).pack(anchor="w", padx=20, pady=10)

    tk.Label(header, text="Diagnosa Penyakit Mata", bg=PRIMARY, fg="white",
             font=("Helvetica", 11)).pack(anchor="w", padx=20)

    # BODY
    body = tk.Frame(page1, bg=BG)
    body.pack(fill="both", expand=True, padx=20, pady=20)

    canvas = tk.Canvas(body, bg=BG, highlightthickness=0)
    scroll = ttk.Scrollbar(body, orient="vertical", command=canvas.yview)

    frame = tk.Frame(canvas, bg=BG)
    frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

    canvas.create_window((0, 0), window=frame, anchor="nw")
    canvas.configure(yscrollcommand=scroll.set)

    canvas.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    input_vars = {}

    semua_gejala = sorted({g for p in rules for g in rules[p]})

    for i, g in enumerate(semua_gejala):
        row = tk.Frame(frame, bg=CARD)
        row.pack(fill="x", pady=8)

        tk.Label(row, text=f"{i+1}. {g}", fg=TEXT, bg=CARD,
                 font=("Helvetica", 10)).pack(side="left", padx=10, pady=10)

        var = tk.StringVar(value="Tidak Pernah")

        combo = ttk.Combobox(row, textvariable=var,
                             values=list(pilihan.keys()), width=15, state="readonly")
        combo.pack(side="right", padx=10)

        input_vars[g] = var

    def proses():
        gejala_input = {g: pilihan[v.get()] for g, v in input_vars.items()}
        hasil = diagnosa_penyakit(rules, gejala_input)

        hasil_sorted = dict(sorted(hasil.items(), key=lambda x: x[1], reverse=True))
        diagnosa = max(hasil, key=hasil.get)

        hasil_text = ""
        for p, v in hasil_sorted.items():
            hasil_text += f"{p}: {v*100:.1f}%\n"

        result_text.set(f"{hasil_text}\nDiagnosa: {diagnosa}")

        show("result")

    tk.Button(page1, text="Lihat Hasil Diagnosa",
              bg=PRIMARY, fg="white", padx=15, pady=10,
              font=("Helvetica", 11, "bold"),
              command=proses).pack(pady=10)

    # ================= PAGE 2 =================
    page2 = tk.Frame(container, bg=BG)
    page2.place(relwidth=1, relheight=1)
    pages["result"] = page2

    # HEADER
    header2 = tk.Frame(page2, bg=PRIMARY, height=80)
    header2.pack(fill="x")

    tk.Label(header2, text="Hasil Diagnosa", bg=PRIMARY,
             fg="white", font=("Helvetica", 16, "bold")).pack(anchor="w", padx=20, pady=20)

    # BODY GRID
    body2 = tk.Frame(page2, bg=BG)
    body2.pack(fill="both", expand=True, padx=20, pady=20)

    left = tk.Frame(body2, bg=CARD, padx=15, pady=15)
    left.pack(side="left", fill="both", expand=True, padx=10)

    right = tk.Frame(body2, bg=CARD, padx=15, pady=15)
    right.pack(side="right", fill="both", expand=True, padx=10)

    # RESULT TEXT
    result_text = tk.StringVar()

    tk.Label(left, text="Ringkasan Hasil",
             fg=TEXT, bg=CARD, font=("Helvetica", 12, "bold")).pack(anchor="w")

    tk.Label(left, textvariable=result_text,
             fg=TEXT, bg=CARD, justify="left").pack(anchor="w", pady=10)

    # DIAGNOSA BOX
    diagnosa_label = tk.Label(right, text="Diagnosa Utama",
                             fg="white", bg=PRIMARY,
                             font=("Helvetica", 14, "bold"), pady=20)
    diagnosa_label.pack(fill="x", pady=10)

    # BACK BUTTON
    tk.Button(page2, text="← Kembali",
              command=lambda: show("form"),
              bg="#374151", fg="white", padx=10, pady=8).pack(pady=10)

    show("form")
    root.mainloop()

