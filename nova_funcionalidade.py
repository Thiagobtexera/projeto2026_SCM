"""
nova_funcionalidade.py — Relatório de SLA das solicitações de mudança
Projeto: projeto2026_SCM (Gerenciamento de Configuração de Software)
Criado no branch feature/relatorio-sla e integrado à main por merge.

Feito por Thiago Barbosa — e-mail: thiagobtexera@hotmail.com
Todos os direitos reservados a Thiago Barbosa.
"""
from collections import Counter
from datetime import datetime, timedelta

from novo import RegistroSolicitacoes

# Prazo máximo de atendimento (SLA) por prioridade
SLA_HORAS = {"alta": 4, "media": 24, "baixa": 72}


def prazo_limite(solicitacao) -> datetime:
    """Data/hora limite de atendimento conforme a prioridade."""
    return solicitacao.criada_em + timedelta(hours=SLA_HORAS[solicitacao.prioridade])


def relatorio_sla(registro: RegistroSolicitacoes, agora: datetime | None = None) -> str:
    """Gera um relatório texto com status, prazo e situação do SLA de cada solicitação."""
    agora = agora or datetime.now()
    linhas = ["RELATÓRIO DE SLA — SOLICITAÇÕES DE MUDANÇA", "-" * 72]
    for s in registro.listar():
        limite = prazo_limite(s)
        situacao = "OK" if s.status == "concluida" or agora <= limite else "ATRASADA"
        linhas.append(f"{s.codigo} | {s.prioridade:<5} | {s.status:<12} | limite {limite:%d/%m %H:%M} | {situacao}")
    total = Counter(s.status for s in registro.listar())
    linhas.append("-" * 72)
    linhas.append("Totais: " + ", ".join(f"{k}={v}" for k, v in sorted(total.items())))
    return "\n".join(linhas)


if __name__ == "__main__":
    reg = RegistroSolicitacoes()
    reg.registrar("Operações - CCO", "Exibir status dos radares no painel", "alta")
    reg.registrar("Operações - Pedágio", "Relatório diário de falhas de PMV", "media")
    reg.registrar("Operações - Tráfego", "Alerta de queda de câmera", "baixa")
    reg.atualizar_status("SM-001", "concluida")
    print(relatorio_sla(reg))
