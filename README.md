# Biomedical Image Masking & Processing with NumPy (DermaMNIST)

[![Portuguese](https://img.shields.io/badge/README-Portugu%C3%AAs-009739?style=flat-square)](README.pt-BR.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-No%20Pixel%20Loops-013243?style=flat-square&logo=numpy&logoColor=white)

> Pure NumPy image processing and segmentation on RGBA dermatoscopic images (`224x224`, DermaMNIST) — using **channel decomposition, zero-copy ROI views, strided slicing, boolean thresholding, and alpha-channel transparency masks** without a single pixel loop.

## Visual Highlights

| RGB + Alpha Channel Split | ROI & Strided Slicing | Boolean Lesion Mask | Alpha Transparency Output |
| :---: | :---: | :---: | :---: |
| ![Channel Split](assets/figure_02.png) | ![ROI Slicing](assets/figure_04.png) | ![Boolean Mask](assets/figure_06.png) | ![Alpha Mask](assets/figure_07.png) |

## Quick Start

```bash
pip install -r requirements.txt

# Segment dark regions & export transparent PNG using the included sample image
python mask_lesion.py sample_data/demo_lesion.png --threshold 120 --channel 2 --save-alpha output.png

# Or explore the executed notebook
jupyter notebook dermamnist_image_masking.ipynb
```

## Verified Results (`dermamnist_image_masking.ipynb`)

- **Array inspection:** `shape=(224, 224, 4)`, `dtype=uint8`; Blue channel (`B`) yielded the highest visual lesion contrast.
- **Memory check (`np.shares_memory`):** ROI view = `True` | independent copy = `False`.
- **Boolean lesion mask:** **`14,437 / 50,176` pixels (`28.77%`)**; mean RGB **`R=138.68 | G=62.80 | B=63.28`**.
- **Limitation noted:** Simple thresholding also captures dark hairs along with the lesion.

## Repository Structure

```text
biomedical-image-masking-numpy/
├── assets/                          # 7 extracted visual outputs
├── mask_lesion.py                   # Reusable NumPy masking CLI
├── dermamnist_image_masking.ipynb   # Complete executed notebook
├── requirements.txt
├── LICENSE                          # MIT
├── .gitignore
├── README.md                        # English (default)
└── README.pt-BR.md                  # Portuguese
```

## License & Contact

MIT © Pedro Chavez Campos · [LinkedIn](https://www.linkedin.com/in/pedro-chavez-campos/) · pedrocampos2005@gmail.com  
*Available for internships and remote freelance Python / image preprocessing work.*
