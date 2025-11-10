import pandas as pd

# Cargar el CSV
df = pd.read_csv("bank.csv")

# Crear encabezado ARFF
with open("bank.arff", "w") as f:
    f.write("@RELATION bank\n\n")
    for column in df.columns:
        if df[column].dtype == object:
            unique_vals = sorted(df[column].dropna().unique())
            f.write(f"@ATTRIBUTE {column} {{{','.join(unique_vals)}}}\n")
        else:
            f.write(f"@ATTRIBUTE {column} NUMERIC\n")
    f.write("\n@DATA\n")
    df.to_csv(f, index=False, header=False)