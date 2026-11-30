"""Choisit l'implémentation testée : votre code (`src/`, par défaut) ou la référence (`solutions/`, en CI).

    python -m pytest labs/01-limiteur-debit            # teste votre travail
    HOKMA_IMPL=solutions python -m pytest              # vérifie que les tests valident la référence
"""
import importlib.util
import os
import sys
from pathlib import Path

import pytest


def charger(lab_dir: Path, module: str):
    dossier = os.environ.get("HOKMA_IMPL", "src")
    chemin = lab_dir / dossier / f"{module}.py"
    spec = importlib.util.spec_from_file_location(f"{lab_dir.name}_{dossier}_{module}", chemin)
    m = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = m
    spec.loader.exec_module(m)
    return m


@pytest.fixture
def lab(request):
    return lambda module: charger(Path(request.fspath).parents[1], module)
