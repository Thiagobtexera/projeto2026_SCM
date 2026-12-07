# Plano de Gerenciamento de Configuração — projeto2026_SCM

> Feito por Thiago Barbosa — thiagobtexera@hotmail.com — Todos os direitos reservados.

## 1. Repositório único
- Repositório remoto oficial: https://github.com/Thiagobtexera/projeto2026_SCM
- Toda versão válida de um artefato (código, documentação ou design) fica no repositório remoto.
- Cada colaborador trabalha numa cópia local obtida com `git clone` e atualizada com `git pull`.

## 2. Itens de configuração (ICs)
| IC | Tipo | Responsável |
|---|---|---|
| `README.md` | Documentação | Gestor do projeto |
| `novo.py` | Código-fonte | Desenvolvimento |
| `nova_funcionalidade.py` | Código-fonte | Desenvolvimento |
| `docs/plano_gerencia_configuracao.md` | Documentação | Gestor do projeto |
| `CHANGELOG.md` | Registro de mudanças | Todos |

## 3. Fluxo de mudança
1. Atualizar a cópia local: `git pull`
2. Criar um branch para a mudança: `git checkout -b feature/<nome>`
3. Alterar ou criar os artefatos
4. Conferir: `git status` e `git diff`
5. Preparar: `git add .`
6. Registrar: `git commit -m "tipo: descrição da mudança"`
7. Integrar na linha principal (`main`) com merge ou Pull Request revisado
8. Publicar: `git push`

## 4. Padrão de mensagens de commit
`feat:` nova funcionalidade · `fix:` correção · `docs:` documentação · `chore:` estrutura/configuração
