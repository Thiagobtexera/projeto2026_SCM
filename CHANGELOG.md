# Histórico de mudanças (CHANGELOG)

> Feito por Thiago Barbosa — thiagobtexera@hotmail.com — Todos os direitos reservados.

## [1.3.0] — 06/12/2026
### Melhoria para o usuário
- Coluna **Vence** com contagem regressiva do SLA ("em 3h 29min", "há 5h 00min"), atualizada a cada minuto.
- Destaque **amarelo** para solicitações com 25% ou menos do prazo restante e indicador "Vencendo em breve".
- Tabela ordenada automaticamente pelo que vence primeiro (atrasadas → vencendo → demais → concluídas).
- Legenda de cores abaixo da tabela.
### Adicionado
- `docs/prints/`: prints das telas exibidos no README.
### Alterado
- `novo.py`: versão 1.3.0.

## [1.2.0] — 06/12/2026
### Adicionado
- `interface.py`: interface gráfica (Tkinter) com indicadores, cadastro de solicitações, tabela com busca,
  atualização de status, destaque das solicitações fora do SLA e janela de relatório.
- Persistência dos dados em `solicitacoes.json` (ignorado pelo Git).
### Alterado
- `novo.py`: versão 1.2.0.
- `README.md`: instruções da interface gráfica.

## [1.1.0] — 06/12/2026
### Adicionado
- `nova_funcionalidade.py`: relatório de SLA das solicitações (prazo por prioridade e situação OK/ATRASADA).
- `CHANGELOG.md`: registro das versões do projeto.
### Alterado
- `novo.py`: método `atualizar_status()` para controlar o andamento das solicitações.
- `README.md`: descrição do projeto, estrutura e fluxo de trabalho com Git.

## [1.0.0] — 06/12/2026
### Adicionado
- `novo.py`: registro de solicitações de mudança do time de operações.
- `docs/plano_gerencia_configuracao.md`: plano de gerenciamento de configuração.
- `.gitignore`.
