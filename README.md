<div align="center">
  <img src="./docs/header.svg" width="100%" alt="KroDen — Fictional Currency Exchange"/>

  ![Python](https://img.shields.io/badge/Python-14161F?style=flat-square&logo=python&logoColor=D4AF37)
  ![CustomTkinter](https://img.shields.io/badge/CustomTkinter-14161F?style=flat-square)
  ![Release](https://img.shields.io/github/v/release/RodrigoSilva01/kroden-app?style=flat-square&color=E11D48&labelColor=14161F)
  ![License](https://img.shields.io/badge/License-MIT-14161F?style=flat-square)
  ![Windows](https://img.shields.io/badge/Platform-Windows-14161F?style=flat-square)

  A desktop currency exchange tool for fictional economies and worldbuilding.

  [**Download**](https://github.com/RodrigoSilva01/kroden-app/releases/latest)
  ·
  [Releases](https://github.com/RodrigoSilva01/kroden-app/releases)
  ·
  [Issues](https://github.com/RodrigoSilva01/kroden-app/issues)

</div>

## Overview

**KroDen** is a Python-based desktop application designed to simplify currency conversions within fictional worlds.

The application converts Gold Kronas, Silver Kronas, Xelims and Copper Coins into Denars (Đ), while providing change calculations and currency equivalence comparisons.

Originally developed as a personal worldbuilding tool, KroDen combines programming, fictional monetary systems and graphical user interface development.

## Features

<p align="center">
  <img src="./docs/features.svg" width="100%" alt="Currency conversion, change calculation, currency matrix and input validation"/>
</p>

Additional features include decimal input support, keyboard shortcuts and a custom dark interface inspired by cyberpunk aesthetics.

## Exchange rates

<p align="center">
  <img src="./docs/exchange-rates.svg" width="100%" alt="Gold Krona: 200 Denars; Silver Krona: 10 Denars; Xelim: 1 Denar; Copper Coin: 0.10 Denar"/>
</p>

<p align="center">
  <sub>All exchange rates are expressed in Denars (Đ), the reference currency of the fictional monetary system.</sub>
</p>

## Getting started

### Windows executable

1. Download the [latest release](https://github.com/RodrigoSilva01/kroden-app/releases/latest).
2. Extract all files.
3. Run `KroDen.exe`.

> Keep the `_internal` directory alongside the executable. Python is not required when using the Windows executable.

### Running from source

Requires Python 3 and Git.

```bash
git clone https://github.com/RodrigoSilva01/kroden-app.git
cd kroden-app
pip install -r requirements.txt
python src/main.py
```

## Tech stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,git,github&theme=dark" alt="Python, Git and GitHub"/>
</p>

| Technology | Purpose |
| :--- | :--- |
| Python | Currency calculations and application logic |
| CustomTkinter | Graphical user interface |
| PyInstaller | Application packaging |
| Git | Version control |

## Roadmap

- [x] Currency conversion
- [x] Graphical user interface
- [x] Change calculation and currency matrix
- [x] Windows executable
- [ ] Code modularization
- [ ] Automated testing

## License

Released under the [MIT License](./LICENSE).

<p align="center">
  <a href="https://github.com/RodrigoSilva01">
    <img src="./docs/footer.svg" width="100%" alt="Developed by Rodrigo Silva"/>
  </a>
</p>
