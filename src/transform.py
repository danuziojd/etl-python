def gerar_mensagem(nome, cartao):
    return f"Olá {nome}, seu cartão {cartao} tem benefícios exclusivos!"

def transform(df):
    df["mensagem"] = df.apply(
        lambda linha: gerar_mensagem(linha["nome"], linha["cartao"]),
        axis=1
    )
    return df
