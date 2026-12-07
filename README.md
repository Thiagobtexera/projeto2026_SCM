# projeto2026_SCM
Projeto de Gerenciamento de Configuração – Projeto de Software (Unopar Anhanguera)

Repositório único e remoto do time de desenvolvimento para controlar as solicitações de mudança
feitas por vários stakeholders do time de operações. Todos os artefatos (código, documentação e design)
ficam aqui na última versão, com histórico e rastreabilidade de cada alteração.

## Estrutura
| Artefato | Descrição |
|---|---|
| `novo.py` | Registro e atualização de status das solicitações de mudança |
| `nova_funcionalidade.py` | Relatório de SLA das solicitações |
| `interface.py` | Interface gráfica (Tkinter) do sistema |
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
