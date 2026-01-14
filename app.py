import tkinter as tk
from tkinter import messagebox, simpledialog
import sqlite3
from datetime import datetime

DB = "database.db"

def conectar():
    return sqlite3.connect(DB)

def init_db():
    conn = conectar()
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS funcionarios (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, cracha TEXT UNIQUE)")
    c.execute("CREATE TABLE IF NOT EXISTS radios (id INTEGER PRIMARY KEY AUTOINCREMENT, numero TEXT UNIQUE, status TEXT)")
    c.execute("""CREATE TABLE IF NOT EXISTS movimentacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        funcionario_id INTEGER,
        radio_id INTEGER,
        saida TEXT,
        retorno TEXT,
        observacao TEXT,
        problema INTEGER)""")
    conn.commit()
    conn.close()

init_db()

def cadastrar_funcionario():
    nome = simpledialog.askstring("Funcionário", "Nome do funcionário:")
    cracha = simpledialog.askstring("Funcionário", "UID do crachá NFC:")
    if nome and cracha:
        try:
            conn = conectar()
            c = conn.cursor()
            c.execute("INSERT INTO funcionarios (nome, cracha) VALUES (?,?)", (nome, cracha))
            conn.commit()
            conn.close()
            messagebox.showinfo("Sucesso", "Funcionário cadastrado")
        except:
            messagebox.showerror("Erro", "Crachá já cadastrado")

def cadastrar_radio():
    numero = simpledialog.askstring("Rádio", "Número do rádio:")
    if numero:
        try:
            conn = conectar()
            c = conn.cursor()
            c.execute("INSERT INTO radios (numero, status) VALUES (?, 'DISPONIVEL')", (numero,))
            conn.commit()
            conn.close()
            messagebox.showinfo("Sucesso", "Rádio cadastrado")
        except:
            messagebox.showerror("Erro", "Rádio já existe")

def listar_status():
    conn = conectar()
    c = conn.cursor()
    c.execute("""SELECT f.nome, r.numero, r.status FROM movimentacoes m
                 JOIN funcionarios f ON f.id=m.funcionario_id
                 JOIN radios r ON r.id=m.radio_id
                 WHERE m.retorno IS NULL""")
    dados = c.fetchall()
    conn.close()
    texto = "\n".join([f"{d[0]} → Rádio {d[1]} ({d[2]})" for d in dados]) or "Nenhum rádio em uso"
    messagebox.showinfo("Status atual", texto)

root = tk.Tk()
root.title("Controle de Rádio NFC")
root.geometry("420x300")

tk.Label(root, text="Controle de Rádio Comunicador", font=("Arial", 16, "bold")).pack(pady=15)

tk.Button(root, text="Cadastrar Funcionário", width=30, command=cadastrar_funcionario).pack(pady=5)
tk.Button(root, text="Cadastrar Rádio", width=30, command=cadastrar_radio).pack(pady=5)
tk.Button(root, text="Ver quem está com rádio", width=30, command=listar_status).pack(pady=5)

tk.Label(root, text="(Integração NFC pode ser ativada depois)", fg="gray").pack(pady=15)

root.mainloop()