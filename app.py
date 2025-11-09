from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import pandas as pd
from flask import send_file
import io

app = Flask(__name__)
BANCO = "banco.db"

# Inicializa banco
def init_db():
    conn = sqlite3.connect(BANCO)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            vencimento TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn = sqlite3.connect(BANCO)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contas ORDER BY id DESC")
    contas = cursor.fetchall()

    # Soma total dos valores
    cursor.execute("SELECT SUM(valor) FROM contas")
    total = cursor.fetchone()[0] or 0

    conn.close()
    return render_template("index.html", contas=contas, total=total)


@app.route("/salvar", methods=["POST"])
def salvar():
    descricao = request.form["descricao"]
    valor = request.form["valor"]
    vencimento = request.form["vencimento"]

    conn = sqlite3.connect(BANCO)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO contas (descricao, valor, vencimento)
        VALUES (?, ?, ?)
    """, (descricao, valor, vencimento))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/editar/<int:id>", methods=["POST"])
def editar(id):
    descricao = request.form["descricao"]
    valor = request.form["valor"]
    vencimento = request.form["vencimento"]

    conn = sqlite3.connect(BANCO)
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE contas
        SET descricao = ?, valor = ?, vencimento = ?
        WHERE id = ?
    """, (descricao, valor, vencimento, id))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/deletar/<int:id>")
def deletar(id):
    conn = sqlite3.connect(BANCO)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM contas WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/exportar")
def exportar_excel():
    conn = sqlite3.connect(BANCO)
    df = pd.read_sql_query("SELECT * FROM contas", conn)
    conn.close()

    # Cria o arquivo Excel em memória
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        df.to_excel(writer, index=False, sheet_name="Contas")
    output.seek(0)

    return send_file(
        output,
        as_attachment=True,
        download_name="contas.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
