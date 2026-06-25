.PHONY: help install install-all test lint format typecheck check figures course-graphs course-visuals notebook clean

PYTHON ?= python
VENV ?= .venv
BIN := $(VENV)/bin

help:
	@echo "make install      Crée .venv et installe le socle + outils de développement"
	@echo "make install-all  Installe aussi Jupyter, logique et outils avancés"
	@echo "make check        Lance lint, tests et vérification des types"
	@echo "make figures      Génère les figures pédagogiques"
	@echo "make notebook     Lance JupyterLab"

$(VENV)/bin/python:
	$(PYTHON) -m venv $(VENV)
	$(BIN)/python -m pip install --upgrade pip

install: $(VENV)/bin/python
	$(BIN)/python -m pip install -e ".[dev]"

install-all: $(VENV)/bin/python
	$(BIN)/python -m pip install -e ".[all]"

test:
	$(BIN)/pytest

lint:
	$(BIN)/ruff check .

format:
	$(BIN)/ruff format .
	$(BIN)/ruff check --fix .

typecheck:
	$(BIN)/mypy

check: lint test typecheck
	$(PYTHON) scripts/check_markdown_images.py

figures:
	$(BIN)/mathlab gallery --output assets/generated
	$(PYTHON) scripts/generate_course_graphs.py

course-graphs:
	$(PYTHON) scripts/generate_course_graphs.py
	$(PYTHON) scripts/check_markdown_images.py

course-visuals:
	$(PYTHON) scripts/generate_course_graphs.py
	$(PYTHON) scripts/generate_course_schemas.py
	$(PYTHON) scripts/insert_mermaid_diagrams.py
	$(PYTHON) scripts/insert_key_experiments.py
	$(PYTHON) scripts/insert_historical_voices.py
	$(PYTHON) scripts/check_markdown_images.py

notebook:
	$(BIN)/jupyter lab

clean:
	rm -rf build dist htmlcov .pytest_cache .mypy_cache .ruff_cache
