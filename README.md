# flake8-typing

[![wemake-python-styleguide](https://img.shields.io/badge/style-wemake-000000.svg)](https://github.com/wemake-services/wemake-python-styleguide)

A plugin for Flake8 that adds type-related checks for Python.

The best tool to teach your LLM how to write idiomatic typing and safe Python code!

## Quickstart

```bash
pip install flake8-typing
```

## Running

```bash
flake8 your_module.py --select=TL
```

## What we are about

The ultimate goal of this project is
to make all people write **exactly** the same `Python typing` code.

|                                        | flake8-pyi | mypy | ruff | flake8-typing |
|:---------------------------------------|:----------:|:----:|:----:|:-------------:|
| Work with .py files?                    |     ❌     |  ✅   |  ✅  |      ✅       |
| Finds typing complex code?             |     ✅     |  🤔  |  ✅  |      ✅       |
| Has a lot of strict rules for typing?  |     ✅    |  ❌  |  ❌  |      ✅       |
| Has a lot of plugins for typing?       |     ❌     |  🤔  |  ❌  |      ✅       |