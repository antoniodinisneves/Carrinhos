import cv2 as cv
import numpy as np
import json

lista_testes = ["1_reta.png"]

with open("testes/data.json", "w", encoding="utf-8") as f:
    f.write("[\n")

    for i in range(len(lista_testes)):
        img = cv.imread(f"testes/testes_png/{lista_testes[i]}", 0)

        if img is None:
            print(f"Erro ao carregar {lista_testes[i]}")
            continue

        y, x = np.where(img == 0)
        coordinates = list(zip(x.tolist(), y.tolist()))

        data = {
            "nome_teste": lista_testes[i],
            "pontos": coordinates
        }

        if i > 0:
            f.write(",\n")

        f.write("  {\n")
        f.write(f'    "nome_teste": {json.dumps(data["nome_teste"])},\n')
        f.write(f'    "pontos": {json.dumps(data["pontos"], separators=(",", ":"))}\n')
        f.write("  }")

        f.write("\n]")
        f.write('\n')