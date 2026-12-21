import cv2 as cv
import numpy as np
import json

lista_testes = ["1_reta.png"]
# lista_testes = ["circulo.png"]

with open("Carrinhos/testes/data.json", "w", encoding="utf-8") as f:
    data_list = []

    for i in range(len(lista_testes)):
        img = cv.imread(f"Carrinhos/testes/testes_png/{lista_testes[i]}", 0)

        y, x = np.where(img == 0)
        coordinates = list(zip(x.tolist(), y.tolist()))

        data = {
            "nome_teste": lista_testes[i],
            "pontos": coordinates,
            "score": coordinates[::20]
        }

        data_list.append(data)

    json.dump(data_list, f, separators=(",", ":"))