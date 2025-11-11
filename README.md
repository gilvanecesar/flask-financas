# Controle de Contas a Pagar - Flask + Python

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Flask](https://img.shields.io/badge/flask-%23000.svg?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

Aplicativo web completo para **cadastro e controle de contas a pagar**, desenvolvido com:
- **Flask** (back-end)
- **Python** (lógica + banco)
- **SQLite** (banco local)
- **HTML/CSS básico** (front-end simples e funcional)


---

### Funcionalidades
- Adicionar nova conta (descrição, valor, data de vencimento, status)
- Listar todas as contas
- Marcar como **paga**
- Excluir conta
- Filtro por status (pendente / paga)
- Banco de dados persistente (`financas.db`)

---

### Como rodar no Linux (testado no Ubuntu/Pop!_OS)

```bash
# 1. Clone o repositório
git clone https://github.com/gilvanecesar/flask-financas.git
cd flask-financas

# 2. Crie ambiente virtual
python3 -m venv venv
source venv/bin/activate

# 3. Instale dependências
pip install flask
