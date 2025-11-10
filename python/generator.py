#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Genera y visualiza el diagrama ER a partir de un archivo .dot
Requisitos:
    pip install graphviz
    Además debe estar instalado Graphviz en el sistema (dot).
"""

from graphviz import Source

def render_er_diagram(dot_path: str, output_name: str = 'diagrama', out_format: str = 'png'):
    """
    Carga un .dot y lo renderiza a una imagen.
    
    :param dot_path: Ruta del archivo .dot de entrada.
    :param output_name: Nombre base del archivo de salida (sin extensión).
    :param out_format: Formato de la imagen de salida (e.g. 'png', 'svg', 'pdf').
    """
    src = Source.from_file(dot_path)
    # Renderiza y abre la imagen automáticamente si el sistema lo permite
    src.render(filename=output_name, format=out_format, view=True)
    print(f"Diagrama generado: {output_name}.{out_format}")

if __name__ == '__main__':
    # Ajusta la ruta si tu .dot está en otro directorio
    render_er_diagram('diagrama.dot', output_name='TiendaRopa_ER', out_format='png')
