# projeto2026_SCM
Projeto de Gerenciamento de Configuração – Projeto de Software (Unopar Anhanguera)

Repositório único e remoto do time de desenvolvimento para controlar as solicitações de mudança
feitas por vários stakeholders do time de operações. Todos os artefatos (código, documentação e design)
ficam aqui na última versão, com histórico e rastreabilidade de cada alteração.

## Telas do sistema (versão 1.3.0)

**Tela principal** — indicadores, cadastro e tabela ordenada pelo que vence primeiro
(vermelho = fora do SLA, amarelo = vencendo em breve, verde = concluída).

![Tela principal](docs/prints/01_tela_principal.png)

**Nova solicitação** — solicitante, descrição e prioridade (alta 4 h, média 24 h, baixa 72 h).

![Nova solicitação](docs/prints/02_nova_solicitacao.png)

**Status atualizado** — a coluna *Vence* mostra a contagem regressiva do prazo, atualizada a cada minuto.

![Status atualizado](docs/prints/03_status_atualizado.png)

**Relatório de SLA**

![Relatório de SLA](docs/prints/04_relatorio_sla.png)

## Estrutura
| Artefato | Descrição |
|---|---|
| `novo.py` | Registro e atualização de status das solicitações de mudança |
| `nova_funcionalidade.py` | Relatório de SLA das solicitações |
| `interface.py` | Interface gráfica (Tkinter) do sistema |
| `docs/prints/` | Prints das telas da interface |
| `docs/plano_gerencia_configuracao.md` | Plano de gerenciamento de configuração |
| `CHANGELOG.md` | Histórico de versões |

## Como colaborar
```bash
git clone https://github.com/Thiagobtexera/projeto2026_SCM.git
cd projeto2026_SCM
git checkout -b feature/minha-mudanca
# altere ou crie os artefatos
git status
git add .
git commit -m "feat: descrição da mudança"
git push -u origin feature/minha-mudanca   # depois abra um Pull Request para a main
```

## Executar
```bash
python interface.py            # interface gráfica (recomendado)
python novo.py                 # modo texto: registro de solicitações
python nova_funcionalidade.py  # modo texto: relatório de SLA
```
Requer Python 3.10+. O Tkinter já vem no instalador do Python para Windows
(no Linux: `sudo apt install python3-tk`). Os dados da interface ficam em `solicitacoes.json`.

Autor: Thiago Barbosa Teixeira — thiagobtexera@hotmail.com — Todos os direitos reservados.
