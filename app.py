import argparse
import json
import sqlite3

def text(value):
    value = value.strip()
    if not value:
        raise ValueError('texto obrigatório')
    return value

def connect(path):
    db = sqlite3.connect(path)
    db.execute('CREATE TABLE IF NOT EXISTS registros (id INTEGER PRIMARY KEY, dados TEXT NOT NULL)')
    return db

def add(db, data):
    cursor = db.execute('INSERT INTO registros(dados) VALUES (?)', (json.dumps(data, ensure_ascii=False),))
    db.commit()
    return cursor.lastrowid

def all_rows(db):
    return [(i, registro(data, i)) for i, data in db.execute('SELECT id, dados FROM registros ORDER BY id')]

def registro(dados, ident):
    try:
        item = json.loads(dados)
        if (not isinstance(item, dict) or not isinstance(item.get('cliente'), str)
                or not item['cliente'].strip()
                or item.get('situacao') not in ('aguardando', 'chamada', 'concluida')):
            raise ValueError()
        return item
    except (ValueError, TypeError) as exc:
        raise ValueError(f'senha {ident} tem registro incompatível') from exc

def get(db, ident):
    row = db.execute('SELECT dados FROM registros WHERE id=?', (ident,)).fetchone()
    if not row:
        raise ValueError('registro não encontrado')
    return registro(row[0], ident)

def save(db, ident, data):
    db.execute('UPDATE registros SET dados=? WHERE id=?', (json.dumps(data, ensure_ascii=False), int(ident)))
    db.commit()

def main():
    parser = argparse.ArgumentParser(description=DESCRICAO)
    parser.add_argument('--db', default='dados.sqlite3', help='caminho do banco SQLite local')
    parser.add_argument('acao', choices=ACOES)
    parser.add_argument('argumentos', nargs='*')
    args = parser.parse_args()
    try:
        with connect(args.db) as db:
            resultado = executar(db, args.acao, args.argumentos)
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
    except (ValueError, TypeError, IndexError, sqlite3.Error) as exc:
        parser.exit(2, 'Erro: ' + str(exc) + '\n')
DESCRICAO = 'Distribui senhas e chama por ordem de chegada.'
ACOES = ['emitir', 'chamar', 'concluir', 'listar']

def executar(db, acao, a):
    if acao == 'emitir':
        if len(a) != 1:
            raise ValueError('use nome do cliente')
        return add(db, {'cliente': text(a[0]), 'situacao': 'aguardando'})
    if acao == 'chamar':
        if a:
            raise ValueError('ação não recebe argumentos')
        db.execute('BEGIN IMMEDIATE')
        for i, r in all_rows(db):
            if r['situacao'] == 'aguardando':
                r['situacao'] = 'chamada'
                save(db, i, r)
                return {**r, 'senha': i}
        raise ValueError('fila vazia')
    if acao == 'concluir':
        if len(a) != 1:
            raise ValueError('use senha')
        ident = int(a[0])
        if not 0 < ident <= 2**63 - 1:
            raise ValueError('senha fora da faixa')
        db.execute('BEGIN IMMEDIATE')
        r = get(db, ident)
        if r['situacao'] != 'chamada':
            raise ValueError('senha não está em atendimento')
        r['situacao'] = 'concluida'
        save(db, ident, r)
        return r
    if a:
        raise ValueError('ação não recebe argumentos')
    return [{**r, 'senha': i} for i, r in all_rows(db)]
if __name__ == '__main__':
    main()
