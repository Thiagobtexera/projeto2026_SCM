"""
novo.py — Registro de solicitações de mudança do time de operações
Projeto: projeto2026_SCM (Gerenciamento de Configuração de Software)

Feito por Thiago Barbosa — e-mail: thiagobtexera@hotmail.com
Todos os direitos reservados a Thiago Barbosa.
"""
from dataclasses import dataclass, field
from datetime import datetime

VERSAO = "1.0.0"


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


if __name__ == "__main__":
    reg = RegistroSolicitacoes()
    reg.registrar("Operações - CCO", "Exibir status dos radares no painel", "alta")
    reg.registrar("Operações - Pedágio", "Relatório diário de falhas de PMV", "media")
    for s in reg.listar():
        print(f"{s.codigo} | {s.prioridade:<5} | {s.status:<12} | {s.solicitante}: {s.descricao}")
    print(f"Versão {VERSAO}")
