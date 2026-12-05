"""
Generates a HTML documentation with Ontospy
"""

from pathlib import Path

import ontospy
from ontospy.gendocs.viz.viz_html_multi import KompleteViz

# Resolve paths relative to this script, regardless of the working directory.
base_dir = Path(__file__).resolve().parent.parent
ontology_dir = base_dir / "ontology"
output_dir = base_dir / "www"

# Loading Ontology files
arquivos_ttl = sorted(str(path) for path in ontology_dir.glob("*.ttl"))
if not arquivos_ttl:
    raise FileNotFoundError(f"No ontology .ttl files found in {ontology_dir}")

# Loading the corresponding RDF Graph
modelo = ontospy.Ontospy(arquivos_ttl, verbose=True)

# Generating the complete HTML documentation
visualizador = KompleteViz(modelo, title="Honeystuff docs")
visualizador.build(str(output_dir))
