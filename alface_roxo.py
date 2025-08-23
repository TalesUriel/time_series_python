# pra que serve uma docstring em python???

# segue exercício de aquecimento...

import sys, io, time
import numpy as np

# Objetivo:
# Implemente um generator "progress_bar" que envolva um iterável e
#  - yielde cada item (como um for normal)
#  - imprima uma barra de progresso única na mesma linha
#  - no final, imprima uma quebra de linha
#
# Regras:
# 1) Se "total" for None, tente usar len(iterable); se não der, levante ValueError
# 2) Formato sugerido:
#    \r[{bar}] {pct:6.2f}% ({i}/{total})
# 3) Use flush=True e end="" nas impressões parciais
# 4) width define o tamanho da barra; fill é o caractere preenchido


def progress_bar(iterable, total=None, width=30, fill="█", show_count=True):
    # TODO: implementar
    # Dicas:
    # - se total é None: tente total = len(iterable) (dentro de try/except)
    # - percorra com enumerate(iterable, 1)
    # - pct = i / total
    # - filled = int(pct * width)
    # - bar = fill * filled + "-" * (width - filled)
    # - print(f"\r[{bar}] {pct*100:6.2f}% ({i}/{total})", end="", flush=True)
    # - ao terminar, print() para quebrar linha
    raise NotImplementedError


#  TESTES 
def _testes():
    print(">> Rodando testes...")

    # Teste 1: mantém os itens (yield)
    try:
        data = list(range(5))
        got = [x for x in progress_bar(data, width=10)]
        assert got == data, "O generator deve devolver os mesmos itens do iterável"
        print("OK - yield dos itens")
    except NotImplementedError:
        print("  Implemente progress_bar")
        return

    # Teste 2: imprime 100% e finaliza com \n
    buf = io.StringIO()
    old = sys.stdout
    try:
        sys.stdout = buf
        for _ in progress_bar(range(3), width=10):
            pass
    finally:
        sys.stdout = old
    out = buf.getvalue()
    assert "100" in out and "%" in out, "Saída final deve mostrar 100%"
    assert out.endswith("\n"), "Deve imprimir quebra de linha no final"
    print("OK - impressão final 100% com newline")

    # Teste 3: sem total e sem len(iterable) -> ValueError
    def gen(n):
        for i in range(n):
            yield i
    err = None
    try:
        for _ in progress_bar(gen(3)):  # sem total e sem len
            pass
    except ValueError as e:
        err = e
    assert err is not None, "Deve levantar ValueError quando total é indeterminado"
    print("OK - erro quando total indeterminado")

    print(" Todos os testes passaram!")

_testes()


