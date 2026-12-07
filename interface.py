"""
interface.py — Interface gráfica (Tkinter) do controle de solicitações de mudança
Projeto: projeto2026_SCM (Gerenciamento de Configuração de Software)

Reaproveita as regras de novo.py (registro e status) e de nova_funcionalidade.py (SLA).
Os dados ficam salvos em solicitacoes.json, na mesma pasta do programa.

Executar:  python interface.py        (Python 3.10+; o Tkinter já vem com o Python)

Feito por Thiago Barbosa — e-mail: thiagobtexera@hotmail.com
Todos os direitos reservados a Thiago Barbosa.
"""
import json
import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import messagebox, ttk

from nova_funcionalidade import SLA_HORAS, prazo_limite, relatorio_sla
from novo import VERSAO, RegistroSolicitacoes, Solicitacao

ARQUIVO_DADOS = Path(__file__).with_name("solicitacoes.json")
STATUS = ("aberta", "em_andamento", "concluida")
STATUS_ROTULO = {"aberta": "Aberta", "em_andamento": "Em andamento", "concluida": "Concluída"}
PRIORIDADES = ("alta", "media", "baixa")

# Paleta da interface
COR_FUNDO = "#f4f5f7"
COR_TOPO = "#0c2340"
COR_PRIMARIA = "#0b5cad"
COR_TEXTO = "#172b4d"
COR_SUAVE = "#5e6c84"


# ---------------------------------------------------------------------------
# Persistência simples em JSON
# ---------------------------------------------------------------------------
def salvar(registro: RegistroSolicitacoes) -> None:
    dados = [
        {**vars(s), "criada_em": s.criada_em.isoformat(timespec="seconds")}
        for s in registro.listar()
    ]
    ARQUIVO_DADOS.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")


def carregar() -> RegistroSolicitacoes:
    registro = RegistroSolicitacoes()
    if ARQUIVO_DADOS.exists():
        for d in json.loads(ARQUIVO_DADOS.read_text(encoding="utf-8")):
            d["criada_em"] = datetime.fromisoformat(d["criada_em"])
            registro._itens.append(Solicitacao(**d))
    return registro


# ---------------------------------------------------------------------------
# Janela principal
# ---------------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self, registro: RegistroSolicitacoes | None = None, persistir: bool = True):
        super().__init__()
        self.registro = registro if registro is not None else carregar()
        self.persistir = persistir
        self.title(f"Controle de Solicitações de Mudança — v{VERSAO}")
        self.geometry("1360x800")
        self.minsize(1100, 680)
        self.configure(bg=COR_FUNDO)
        self._estilos()
        self._montar_topo()
        self._montar_corpo()
        self.atualizar_tela()

    # ----------------------------------------------------------------- estilos
    def _estilos(self) -> None:
        st = ttk.Style(self)
        st.theme_use("clam")
        base = ("DejaVu Sans", 10)
        st.configure(".", font=base, background=COR_FUNDO, foreground=COR_TEXTO)
        st.configure("Card.TFrame", background="white", relief="solid", borderwidth=1)
        st.configure("Card.TLabel", background="white", foreground=COR_TEXTO)
        st.configure("Titulo.TLabel", background="white", font=("DejaVu Sans", 12, "bold"))
        st.configure("Suave.TLabel", background="white", foreground=COR_SUAVE, font=("DejaVu Sans", 9))
        st.configure("Num.TLabel", background="white", font=("DejaVu Sans", 22, "bold"))
        st.configure("TButton", padding=(12, 6))
        st.configure("Primario.TButton", background=COR_PRIMARIA, foreground="white", borderwidth=0)
        st.map("Primario.TButton", background=[("active", "#094a8c")])
        st.configure("Treeview", rowheight=30, font=base, background="white", fieldbackground="white")
        st.configure("Treeview.Heading", font=("DejaVu Sans", 10, "bold"), background="#e9ecf1", foreground=COR_SUAVE)
        st.configure("TCombobox", padding=4)
        st.configure("TEntry", padding=4)

    # ------------------------------------------------------------------- topo
    def _montar_topo(self) -> None:
        topo = tk.Frame(self, bg=COR_TOPO, height=56)
        topo.pack(fill="x")
        tk.Label(topo, text="■", fg="#56ccf2", bg=COR_TOPO, font=("DejaVu Sans", 18)).pack(side="left", padx=(18, 6))
        tk.Label(topo, text="Controle de Solicitações de Mudança", fg="white", bg=COR_TOPO,
                 font=("DejaVu Sans", 14, "bold")).pack(side="left", pady=12)
        tk.Label(topo, text=f"projeto2026_SCM · versão {VERSAO}", fg="#c9d6e8", bg=COR_TOPO,
                 font=("DejaVu Sans", 10)).pack(side="right", padx=18)

    # ------------------------------------------------------------------ corpo
    def _montar_corpo(self) -> None:
        corpo = ttk.Frame(self, padding=16)
        corpo.pack(fill="both", expand=True)
        corpo.columnconfigure(1, weight=1)
        corpo.rowconfigure(1, weight=1)

        # Indicadores
        self.ind = {}
        faixa = ttk.Frame(corpo)
        faixa.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 12))
        for i, (chave, rotulo, cor) in enumerate([
            ("total", "Total", COR_TEXTO), ("aberta", "Abertas", "#974f0c"),
            ("em_andamento", "Em andamento", "#0747a6"), ("concluida", "Concluídas", "#006644"),
            ("atrasada", "Fora do SLA", "#bf2600"),
        ]):
            faixa.columnconfigure(i, weight=1)
            card = ttk.Frame(faixa, style="Card.TFrame", padding=(14, 8))
            card.grid(row=0, column=i, sticky="ew", padx=(0 if i == 0 else 10, 0))
            ttk.Label(card, text=rotulo, style="Suave.TLabel").pack(anchor="w")
            lbl = ttk.Label(card, text="0", style="Num.TLabel", foreground=cor)
            lbl.pack(anchor="w")
            self.ind[chave] = lbl

        # Formulário de nova solicitação
        form = ttk.Frame(corpo, style="Card.TFrame", padding=16)
        form.grid(row=1, column=0, sticky="nsw", padx=(0, 14))
        ttk.Label(form, text="Nova solicitação", style="Titulo.TLabel").pack(anchor="w", pady=(0, 10))
        ttk.Label(form, text="Solicitante", style="Suave.TLabel").pack(anchor="w")
        self.ent_solicitante = ttk.Combobox(form, width=30, values=(
            "Operações - CCO", "Operações - Pedágio", "Operações - Tráfego", "Operações - Manutenção"))
        self.ent_solicitante.pack(anchor="w", pady=(2, 10), fill="x")
        ttk.Label(form, text="Descrição da mudança", style="Suave.TLabel").pack(anchor="w")
        self.txt_descricao = tk.Text(form, width=32, height=5, font=("DejaVu Sans", 10), relief="solid",
                                     borderwidth=1, highlightthickness=0, wrap="word")
        self.txt_descricao.pack(anchor="w", pady=(2, 10), fill="x")
        ttk.Label(form, text="Prioridade (prazo de atendimento)", style="Suave.TLabel").pack(anchor="w")
        self.cb_prioridade = ttk.Combobox(form, state="readonly", width=32, values=[
            f"{p} — {SLA_HORAS[p]} h" for p in PRIORIDADES])
        self.cb_prioridade.current(1)
        self.cb_prioridade.pack(anchor="w", pady=(2, 14), fill="x")
        ttk.Button(form, text="Registrar solicitação", style="Primario.TButton",
                   command=self.registrar).pack(fill="x")

        ttk.Separator(form).pack(fill="x", pady=16)
        ttk.Label(form, text="Atualizar status da selecionada", style="Titulo.TLabel").pack(anchor="w", pady=(0, 8))
        self.cb_status = ttk.Combobox(form, state="readonly", width=32,
                                      values=[STATUS_ROTULO[s] for s in STATUS])
        self.cb_status.current(1)
        self.cb_status.pack(anchor="w", pady=(0, 10), fill="x")
        ttk.Button(form, text="Atualizar status", command=self.mudar_status).pack(fill="x")
        ttk.Button(form, text="Relatório de SLA", command=self.abrir_relatorio).pack(fill="x", pady=(10, 0))

        # Tabela de solicitações
        tab = ttk.Frame(corpo, style="Card.TFrame", padding=12)
        tab.grid(row=1, column=1, sticky="nsew")
        tab.rowconfigure(1, weight=1)
        tab.columnconfigure(0, weight=1)
        topo_tab = ttk.Frame(tab, style="Card.TFrame")
        topo_tab.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        ttk.Label(topo_tab, text="Solicitações registradas", style="Titulo.TLabel").pack(side="left")
        self.ent_busca = ttk.Entry(topo_tab, width=26)
        self.ent_busca.pack(side="right")
        self.ent_busca.bind("<KeyRelease>", lambda _e: self.atualizar_tela())
        ttk.Label(topo_tab, text="Buscar:", style="Suave.TLabel").pack(side="right", padx=6)

        colunas = ("codigo", "solicitante", "descricao", "prioridade", "status", "limite", "sla")
        self.tree = ttk.Treeview(tab, columns=colunas, show="headings", selectmode="browse")
        for col, titulo, larg in [
            ("codigo", "Código", 75), ("solicitante", "Solicitante", 165), ("descricao", "Descrição", 255),
            ("prioridade", "Prioridade", 90), ("status", "Status", 120), ("limite", "Prazo (SLA)", 110),
            ("sla", "Situação", 95),
        ]:
            self.tree.heading(col, text=titulo)
            self.tree.column(col, width=larg, minwidth=60, stretch=(col == "descricao"),
                             anchor="w" if col in ("solicitante", "descricao") else "center")
        self.tree.tag_configure("ATRASADA", background="#ffebe6", foreground="#bf2600")
        self.tree.tag_configure("concluida", foreground="#006644")
        barra = ttk.Scrollbar(tab, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=barra.set)
        self.tree.grid(row=1, column=0, sticky="nsew")
        barra.grid(row=1, column=1, sticky="ns")

        self.status_bar = tk.Label(self, anchor="w", bg="#e9ecf1", fg=COR_SUAVE, padx=12, font=("DejaVu Sans", 9))
        self.status_bar.pack(fill="x", side="bottom")

    # ---------------------------------------------------------------- ações
    def registrar(self) -> None:
        solicitante = self.ent_solicitante.get().strip()
        descricao = self.txt_descricao.get("1.0", "end").strip()
        if not solicitante or not descricao:
            messagebox.showwarning("Campos obrigatórios", "Informe o solicitante e a descrição da mudança.")
            return
        prioridade = self.cb_prioridade.get().split(" ")[0]
        item = self.registro.registrar(solicitante, descricao, prioridade)
        self._persistir()
        self.txt_descricao.delete("1.0", "end")
        self.atualizar_tela(f"{item.codigo} registrada para {solicitante}.")

    def mudar_status(self) -> None:
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Selecione", "Selecione uma solicitação na tabela.")
            return
        novo = STATUS[self.cb_status.current()]
        item = self.registro.atualizar_status(sel[0], novo)
        self._persistir()
        self.atualizar_tela(f"{item.codigo} agora está {STATUS_ROTULO[novo].lower()}.")

    def abrir_relatorio(self) -> None:
        jan = tk.Toplevel(self)
        jan.title("Relatório de SLA")
        jan.configure(bg="white")
        txt = tk.Text(jan, width=88, height=18, font=("DejaVu Sans Mono", 10), relief="flat", padx=14, pady=12)
        txt.insert("1.0", relatorio_sla(self.registro))
        txt.configure(state="disabled")
        txt.pack(fill="both", expand=True)
        ttk.Button(jan, text="Fechar", command=jan.destroy).pack(pady=10)

    def _persistir(self) -> None:
        if self.persistir:
            salvar(self.registro)

    # ------------------------------------------------------------- atualização
    def atualizar_tela(self, mensagem: str | None = None) -> None:
        agora = datetime.now()
        filtro = self.ent_busca.get().strip().lower() if hasattr(self, "ent_busca") else ""
        self.tree.delete(*self.tree.get_children())
        cont = {"total": 0, "aberta": 0, "em_andamento": 0, "concluida": 0, "atrasada": 0}
        for s in self.registro.listar():
            limite = prazo_limite(s)
            situacao = "OK" if s.status == "concluida" or agora <= limite else "ATRASADA"
            cont["total"] += 1
            cont[s.status] += 1
            cont["atrasada"] += situacao == "ATRASADA"
            if filtro and filtro not in f"{s.codigo} {s.solicitante} {s.descricao}".lower():
                continue
            tags = (situacao,) if situacao == "ATRASADA" else ((s.status,) if s.status == "concluida" else ())
            self.tree.insert("", "end", iid=s.codigo, tags=tags, values=(
                s.codigo, s.solicitante, s.descricao, s.prioridade, STATUS_ROTULO[s.status],
                f"{limite:%d/%m %H:%M}", situacao))
        for chave, lbl in self.ind.items():
            lbl.configure(text=str(cont[chave]))
        origem = ARQUIVO_DADOS.name if self.persistir else "memória"
        self.status_bar.configure(text=(mensagem or "Pronto.") + f"   ·   Dados: {origem}   ·   Feito por Thiago Barbosa")


if __name__ == "__main__":
    App().mainloop()
