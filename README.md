
# 🧙 FantasyForge

> **A Modular Procedural Content Generation (PCG) Engine for Fantasy Character Names**


<p align="center">
  <img src="assets/banner.png" alt="FantasyForge Banner">
</p>

## Badges

![Python](https://img.shields.io/badge/Python-3.13-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Architecture](https://img.shields.io/badge/Architecture-Layered-orange)

---

# Overview

FantasyForge is a updated version of Python project silly name generator from the book Impractical Python Projects by Lee Vaughan demonstrating procedural content generation using clean architecture, OOP, layered design, Factory and Repository patterns, JSON persistence, duplicate prevention and statistics tracking.

---

# Features

- Generate fantasy names
- Elf, Human, Orc and Dwarf support
- Duplicate prevention
- JSON persistence
- Statistics dashboard
- Layered architecture
- Easy extension for new races
- Custom exceptions


# Architecture


```text
main.py
   ↓
CLI
   ↓
Service Layer
   ↓
Generators
   ↓
Repository
   ↓
Storage
   ↓
JSON
```

# Project Structure

fantasyforge/
├── assets/
│   ├── banner.png
│   └── demo.gif
├── data/
│   ├── generated/
│   └── syllables/
├── docs/
│   ├── architecture.png
│   ├── class-diagram.png
│   ├── sequence-diagram.png
│   └── screenshots/
├── src/
├── tests/
├── README.md
├── LICENSE
├── requirements.txt
└── main.py


## Folder Responsibilities

| Folder | Purpose |
|---|---|
|src|Application source|
|algorithms|Generation logic|
|generators|Race generators|
|services|Business logic|
|repository|Persistence abstraction|
|storage|JSON I/O|
|data|Datasets & generated names|
|tests|Unit tests|
|docs|Documentation & diagrams|
|assets|Banner & GIF|


# Software Metrics

| Metric | Value |
|---|---|
|Language|Python|
|Architecture|Layered|
|Design Patterns|Factory, Repository, Service Layer|
|Storage|JSON|
|Dependencies|Standard Library Only|
|Supported Races|4|


# Screenshots


## Main Menu

<p align="center">
  <img src="assets/docs/screenshots/main-menu.png" alt="FantasyForge Banner">
</p>

## Generated Names

<p align="center">
  <img src="assets/docs/screenshots/generated-names.png" alt="FantasyForge Banner">
</p>

## Statistics

<p align="center">
  <img src="assets/docs/screenshots/statistics.png" alt="FantasyForge Banner">
</p>

## Invalid Input

<p align="center">
  <img src="assets/docs/screenshots/invalid-options.png" alt="FantasyForge Banner">
</p>

---

# Demo GIF

Replace with:

`assets/demo.gif`

Record:
1. Start application
2. Generate names
3. View statistics
4. Exit

---

# Installation

```bash
git clone https://github.com/<subhramandal-codes>/FantasyForge.git
cd FantasyForge
python main.py
```

---

# Usage

1. Launch program
2. Choose race
3. Generate names
4. View statistics
5. Exit

---

# Example Output

```text
Select Race
1. Elf
2. Human
3. Orc
4. Dwarf

Generated:
Aelar
Sylvaris
Luthien
```

---

# Algorithms

- Random syllable selection
- Name composition
- Duplicate detection
- Repository lookup
- JSON persistence

---

# Design Patterns

- Factory Pattern
- Repository Pattern
- Service Layer
- Abstract Base Class
- Separation of Concerns

---

# Future Roadmap

- SQLite backend
- GUI
- REST API
- PyPI package
- Automated tests
- More races
- Configurable rules

---

# Contributing

Contributions and suggestions are welcome.

---

# License

MIT License.

---

# Author

**Subhra Mandal**

MCA Student • Python Developer

