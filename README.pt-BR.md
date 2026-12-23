# Processamento e Máscaras em Imagens Biomédicas com NumPy (DermaMNIST)

[![English](https://img.shields.io/badge/README-English-0969DA?style=flat-square)](README.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Sem%20La%C3%A7os-013243?style=flat-square&logo=numpy&logoColor=white)

> Manipulação e segmentação de imagens dermatoscópicas RGBA (`224x224`, DermaMNIST) puramente em **NumPy** — decomposição de canais, recorte de ROI com *view* vs cópia, slicing com passo, máscaras booleanas e transparência alfa, **sem laços sobre pixels**.

## Destaques Visuais

| Separação de Canais | ROI e Slicing com Passo | Máscara Booleana | Máscara Alfa (Transparência) |
| :---: | :---: | :---: | :---: |
| ![Canais](assets/figure_02.png) | ![ROI](assets/figure_04.png) | ![Máscara](assets/figure_06.png) | ![Alfa](assets/figure_07.png) |

## Quick Start (Roda Direto)

```bash
pip install -r requirements.txt
python mask_lesion.py sample_data/demo_lesion.png --threshold 120 --channel 2 --save-alpha output.png
```

## Resultados Verificados (`dermamnist_image_masking.ipynb`)

- **Array:** `shape=(224, 224, 4)`, `uint8`; canal Azul (`B`) apresentou o melhor contraste entre lesão e pele.
- **Memória (`np.shares_memory`):** ROI como *view* = `True` | cópia independente = `False`.
- **Segmentação booleana:** **`14.437 / 50.176 pixels` (`28,77%`)**; média RGB da lesão **`R=138,68 | G=62,80 | B=63,28`**.
- **Limitação observada:** limiar simples também captura pelos escuros sobre a lesão.

## Licença e Contato

MIT © Pedro Chavez Campos · [LinkedIn](https://www.linkedin.com/in/pedro-chavez-campos/) · pedrocampos2005@gmail.com
