from extract import extract
from transform import transform
from load import load

def run():
    entrada = "../data/clientes.csv"
    saida = "../data/clientes_processados.csv"

    df = extract(entrada)
    df = transform(df)
    load(df, saida)

    print(" Pipeline executada com sucesso!")

if __name__ == "__main__":
    run()
