# Fila por Senha

Versão inicial em desenvolvimento.

Distribui senhas e chama por ordem de chegada.

## Requisitos e uso

Python 3.13, somente biblioteca padrão. No terminal, execute na pasta do projeto:

```powershell
python app.py --db amostra.sqlite3 emitir "Pessoa A"
python app.py --db amostra.sqlite3 emitir "Pessoa B"
python app.py --db amostra.sqlite3 chamar
python app.py --db amostra.sqlite3 concluir 1
```

Use `python app.py --help` para ver ações. Argumentos com espaços devem ficar entre aspas. O banco `dados.sqlite3` é criado na pasta atual; `--db caminho` escolhe outro arquivo.

## Testes

```powershell
python teste.py
```

Os testes usam dados fictícios em uma pasta temporária.

## Limites

Ordem de chegada simples, sem prioridade ou múltiplos guichês; chamadas podem ficar em atendimento simultaneamente. Aplicação local para uso individual; faça cópias do banco.

Comece os exemplos em uma pasta sem banco de dados ou use um arquivo novo com `--db`. Os identificadores ilustrados pressupõem um banco vazio.

## Evidência de teste

A suíte e o roteiro em Python 3.13.3 no Windows verificaram ordem, reabertura, fila vazia, banco incompatível, duas chamadas e duas tentativas de concluir a mesma senha em processos separados.

## Pendências e privacidade

A chamada e a conclusão usam transações SQLite locais. Duas chamadas podem ficar em andamento ao mesmo tempo. Apenas uma conclusão da mesma senha pode passar. A listagem e a chamada usam o ID SQLite. A chamada sinaliza uma fila incompatível para evitar desrespeitar a ordem. Trava prolongada, rede e outros sistemas de arquivos seguem sem ensaio. O banco contém nomes legíveis.

## Contribuição e licença

Use nomes fictícios e mantenha bancos reais fora do Git. Consulte a [licença MIT](LICENSE).
