# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
from pathlib import Path
import re
import shutil
import subprocess

# -- Project information -----------------------------------------------------

def _read_cmake_version() -> str:
    cmake_path = Path(__file__).resolve().parent.parent / 'CMakeLists.txt'
    cmake_text = cmake_path.read_text(encoding='utf-8')
    match = re.search(r'project\([^)]*VERSION\s+([0-9]+\.[0-9]+\.[0-9]+)', cmake_text, re.IGNORECASE | re.DOTALL)
    if not match:
        raise RuntimeError(f'Could not find project VERSION in {cmake_path}')
    return match.group(1)

project = 'bstr'
copyright = '2026, Conny Gustafsson'
author = 'Conny Gustafsson'
release = _read_cmake_version()

# -- General configuration ---------------------------------------------------

templates_path = ['_templates']

extensions = [
    'sphinx_design',
    'sphinx.ext.githubpages',
    'sphinxcontrib.mermaid',
    'breathe',
]

# -- Breathe configuration ---------------------------------------------------

breathe_projects = {
    'bstr': '_build/doxygen/xml',
}
breathe_default_project = 'bstr'
breathe_domain_by_extension = {"h": "c"}


# Run Doxygen automatically if installed
docs_dir = os.path.abspath(os.path.dirname(__file__))
doxyfile_path = os.path.join(docs_dir, 'Doxyfile')
doxygen_cmd = shutil.which('doxygen')

# Also check for local virtualenv binary if not in system PATH
if not doxygen_cmd:
    venv_doxygen = os.path.abspath(os.path.join(docs_dir, '..', '.venv', 'bin', 'doxygen'))
    if os.path.exists(venv_doxygen):
        doxygen_cmd = venv_doxygen

if doxygen_cmd and os.path.exists(doxyfile_path):
    os.makedirs(os.path.join(docs_dir, '_build', 'doxygen'), exist_ok=True)
    doxygen_env = os.environ.copy()
    doxygen_env['PROJECT_VERSION'] = release
    subprocess.run([doxygen_cmd, 'Doxyfile'], cwd=docs_dir, env=doxygen_env, check=True)


exclude_patterns = [
    '_build',
    '.venv',
    'README.md',
    'requirements*.txt'
]


# -- Options for HTML output -------------------------------------------------

html_theme = 'furo'
html_title = f"{project} {release} documentation"

source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}
