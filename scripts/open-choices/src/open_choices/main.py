import json
from pathlib import Path

import questionary
from playlist_op.main import calcular_expresión

archivo = Path(__file__).parents[4] / "choices.json"
opts_str = archivo.read_text(encoding="utf-8")
opts_dict: dict[str, str] = json.loads(opts_str)


def open_choices():
    opt: str = questionary.select("¿Cuál ejecutar?", choices=list(opts_dict.keys()) + ["salir"]).ask()

    if opt == "salir":
        print("Saliendo...")
        return

    calcular_expresión(opts_dict[opt])


def all_choices():
    for nombre_op, exp_op in opts_dict.items():
        print(f"Calculando: {nombre_op}")
        calcular_expresión(exp_op)
