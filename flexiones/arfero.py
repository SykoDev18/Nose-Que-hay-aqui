import pandas as pd
import os
import tkinter as tk
from tkinter import filedialog

def csv_to_arff(csv_file):
    # Intentar detectar separador automáticamente
    try:
        df = pd.read_csv(csv_file, sep=None, engine='python')
    except pd.errors.ParserError:
        # Si falla, pedir al usuario el separador
        sep = input("No se pudo detectar el separador. Ingresa ',' o ';': ")
        df = pd.read_csv(csv_file, sep=sep)

    # Nombre del archivo de salida (igual nombre, extensión .arff)
    arff_file = os.path.splitext(csv_file)[0] + ".arff"
    relation_name = os.path.splitext(os.path.basename(csv_file))[0]

    with open(arff_file, "w", encoding="utf-8") as f:
        # Encabezado
        f.write(f"@RELATION {relation_name}\n\n")

        # Definir atributos
        for col in df.columns:
            if df[col].dtype == "object":
                values = sorted(map(str, df[col].dropna().unique()))
                values_str = ",".join(values)
                f.write(f"@ATTRIBUTE {col} {{{values_str}}}\n")
            else:
                f.write(f"@ATTRIBUTE {col} NUMERIC\n")

        f.write("\n@DATA\n")
        for _, row in df.iterrows():
            f.write(",".join(str(x) for x in row.values) + "\n")

    print(f"✅ Archivo ARFF generado: {arff_file}")


# --- Interfaz para seleccionar archivo ---
root = tk.Tk()
root.withdraw()

csv_file = filedialog.askopenfilename(
    title="Selecciona un archivo CSV",
    filetypes=[("CSV files", "*.csv"), ("Todos los archivos", "*.*")]
)

if csv_file:
    csv_to_arff(csv_file)
else:
    print("❌ No se seleccionó ningún archivo.")
