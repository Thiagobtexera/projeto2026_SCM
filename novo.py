"""
novo.py — Registro de solicitações de mudança do time de operações
Projeto: projeto2026_SCM (Gerenciamento de Configuração de Software)

Feito por Thiago Barbosa — e-mail: thiagobtexera@hotmail.com
Todos os direitos reservados a Thiago Barbosa.
"""
from dataclasses import dataclass, field
from datetime import datetime

VERSAO = "1.3.0"
# Mudanças realizadas 06/12/2026 21:55 — atualização de status das solicitações
# Mudanças realizadas 06/12/2026 22:45 — versão 1.2.0 com interface gráfica (interface.py)
# Mudanças realizadas 06/12/2026 22:50 — versão 1.3.0 com alerta visual e contagem regressiva do SLA


@dataclass
class Solicitacao:
    """Solicitação de mudança feita por um stakeholder do time de operações."""
    codigo: str
    solicitante: str
    descricao: str
    prioridade: str = "media"          # baixa | media | alta
    status: str = "aberta"             # aberta | em_andamento | concluida
    criada_em: datetime = field(default_factory=datetime.now)


class RegistroSolicitacoes:
    """Mantém a lista de solicitações em memória."""

    def __init__(self):
        self._itens: list[Solicitacao] = []

    def registrar(self, solicitante: str, descricao: str, prioridade: str = "media") -> Solicitacao:
        if prioridade not in ("baixa", "media", "alta"):
            raise ValueError("Prioridade inválida: use baixa, media ou alta.")
        codigo = f"SM-{len(self._itens) + 1:03d}"
        item = Solicitacao(codigo, solicitante, descricao, prioridade)
        self._itens.append(item)
        return item

    def listar(self) -> list[Solicitacao]:
        return list(self._itens)

    def atualizar_status(self, codigo: str, novo_status: str) -> Solicitacao:
        """Altera o status de uma solicitação (mudança pedida pelo CCO)."""
        if novo_status not in ("aberta", "em_andamento", "concluida"):
            raise ValueError("Status inválido: use aberta, em_andamento ou concluida.")
        for item in self._itens:
            if item.codigo == codigo:
                item.status = novo_status
                return item
        raise KeyError(f"Solicitação {codigo} não encontrada.")


if __name__ == "__main__":
    reg = RegistroSolicitacoes()
    reg.registrar("Operações - CCO", "Exibir status dos radares no painel", "alta")
    reg.registrar("Operações - Pedágio", "Relatório diário de falhas de PMV", "media")
    reg.atualizar_status("SM-001", "em_andamento")
    for s in reg.listar():
        print(f"{s.codigo} | {s.prioridade:<5} | {s.status:<12} | {s.solicitante}: {s.descricao}")
    print(f"Versão {VERSAO}")
