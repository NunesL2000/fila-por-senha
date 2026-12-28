import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class Teste(unittest.TestCase):

    def test_fluxo(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        db = str(Path(tmp.name) / 'dados.sqlite3')

        def call(*args):
            return subprocess.run([sys.executable, '-X', 'utf8', 'app.py', '--db', db, *args], capture_output=True, text=True, encoding='utf-8')

        def run(*args):
            result = call(*args)
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

        def fails(*args):
            self.assertNotEqual(call(*args).returncode, 0)
        fails('chamar')
        run('emitir', 'Ana')
        run('emitir', 'Bruno')
        fails('concluir', '2')
        self.assertEqual(run('chamar')['senha'], 1)
        run('concluir', '1')
        self.assertEqual(run('chamar')['senha'], 2)
        fails('concluir', '1')
        run('emitir','Cris')
        run('emitir','Dani')
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=2) as pool:
            ids = list(pool.map(lambda _: run('chamar')['senha'],range(2)))
        self.assertEqual(sorted(ids),[3,4])
if __name__ == '__main__':
    unittest.main()
