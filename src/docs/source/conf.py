import os
import sys
 
# Add your package root to PYTHONPATH
sys.path.insert(0, os.path.abspath('../..'))

html_title = "AltairAnt"
project = 'altair-ant'
copyright = '2026, Sarbadal Pal'
author = 'Sarbadal Pal'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    # 'sphinx.ext.viewcode',
    'myst_parser',
    'sphinx_togglebutton',
    'sphinx_copybutton',
]

templates_path = ['_templates']
exclude_patterns = []

html_context = { 
    "READTHEDOCS": False,
    "display_lower_left": False,
}
 
# html_theme = 'furo'
html_theme = 'sphinx_rtd_theme'
# html_permalinks_icon = '<span>#</span>'
# html_theme = 'sphinxawesome_theme'
html_last_updated_use_utc = True
html_last_updated_fmt = "%Y, %B %-d UTC"
 
html_static_path = ['_static']
html_css_files = [
    'custom.css',
]

html_allow_unsafe = True
html_show_sphinx = False
html_copy_source = False
html_show_sourcelink = False
