import tkinter as tk
from tkinter import ttk

# CRIAR FUNÇÃO PARA CONVERTER
def converter():

    try:
        valor = entrada_valor.get()
        valor = valor.replace(",", ".")
        valor = float(valor)

        moeda = combo_moeda.get()

        valor_em_brl = valor * taxas[moeda]

        brl = valor_em_brl
        usd = valor_em_brl / taxas["USD"]
        eur = valor_em_brl / taxas["EUR"]
        ars = valor_em_brl / taxas["ARS"]

        resultado = f"""
Conversões💰:

🇧🇷 Real: {brl:.2f}
🇺🇸 Dólar: {usd:.2f}
🇪🇺 Euro: {eur:.2f}
🇦🇷 Peso Argentino: {ars:.2f}
"""

        label_resultado.config(text=resultado)

    except:
        label_resultado.config(
            text="Digite um valor numérico válido."
        )
    
    print(valor_em_brl)
    print(valor)
    print(moeda)

# TAXAS DE CONVERSÃO
taxas = {
    "BRL": 1.0,
    "USD": 5.50,
    "EUR": 6.40,
    "ARS": 0.005
}

# CRIAR JANELA
janela = tk.Tk() #cria a janela
janela.configure(bg="#E4FFE4")
janela.title("Conversor de Moedas") #titulo da janbela
janela.geometry("500x400") #define o tamanho

# CRIAR CAMPO PARA ADICIONAR VALOR
#Label é um componente visual que serve para exibir texto na tela.
#tk é a biblioteca que estamos usando
label_valor = tk.Label(
    janela, 
    text="Digite o valor:",
    bg="#E4FFE4"
) #label_valor é um variavel

label_valor.pack(pady=5) #adiciona o componente criado na tela

entrada_valor = tk.Entry(janela) #entry caixa onde o usuario pode digitar
entrada_valor.pack(pady=5) 

# CRIAR SELEÇÃO DO TIPO DE MOEDA
label_moeda = tk.Label(
    janela,
    text="Selecione a moeda deste valor:",
    justify="left",
    bg="#B5CEB5"
)

label_moeda.pack(pady=5)

combo_moeda = ttk.Combobox(
    janela,
    values=["BRL", "USD", "EUR", "ARS"]  #peso argentino: ARS
)

combo_moeda.pack(pady=5)
combo_moeda.current(0)

# CRIAR BOTÃO
botao_converter = tk.Button(
    janela,
    text="Converter",
    command=converter,
    bg="#754C0F",
    fg="white",
    font=("Arial", 10, "bold")
)

botao_converter.pack(pady=10)

# CRIAR ÁREA PARA MOSTAR O RESULTADO
label_resultado = tk.Label(
    janela,
    text="Os resultados aparecerão aqui",
    justify="left",
    fg="#203820",
    bg="white",
    bd=1,
    padx=15,
    pady=15,
    font=("Arial", 10, "bold")
    
)

label_resultado.pack(pady=20)


janela.mainloop() #mantem a janela aberta