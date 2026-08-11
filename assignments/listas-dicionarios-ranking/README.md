# 📘 Assignment: Listas e Dicionarios na Pratica: Ranking de Notas

## 🎯 Objective

Praticar algoritmos iniciais com listas e dicionarios em Python, organizando notas de estudantes e gerando um ranking simples. Ao final, voce vai aplicar busca, agregacao e ordenacao para resolver um problema real.

## 📝 Tasks

### 🛠️	Organizar Dados dos Estudantes

#### Description
Crie uma funcao chamada `build_student_records(names, scores)` que receba duas listas do mesmo tamanho e devolva uma lista de dicionarios no formato `{"name": "...", "score": ...}`.

#### Requirements
Completed program should:

- Receber duas listas: uma com nomes e outra com notas inteiras
- Criar um dicionario por estudante com as chaves `name` e `score`
- Retornar uma lista com todos os dicionarios na mesma ordem de entrada


### 🛠️	Calcular Estatisticas da Turma

#### Description
Crie uma funcao chamada `class_summary(records)` que analise os registros e retorne um dicionario com informacoes gerais da turma.

#### Requirements
Completed program should:

- Retornar `count` com a quantidade de estudantes
- Retornar `average` com a media das notas
- Retornar `best_student` com o nome de quem teve a maior nota
- Em caso de empate na maior nota, manter o primeiro estudante encontrado


### 🛠️	Gerar Ranking Final

#### Description
Crie uma funcao chamada `build_ranking(records)` que devolva uma nova lista ordenada da maior para a menor nota.

#### Requirements
Completed program should:

- Ordenar os estudantes por `score` em ordem decrescente
- Em caso de empate, ordenar alfabeticamente por `name`
- Retornar uma nova lista sem alterar a lista original
- Exemplo de formato esperado: `[{"name": "Ana", "score": 95}, {"name": "Bruno", "score": 90}]`
