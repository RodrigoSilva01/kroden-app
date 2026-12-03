import os
import sys
import customtkinter as ctk

# Caminho de arquivos compatível com PyInstaller e desenvolvimento
def caminho_recurso(relativo):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relativo)
    raiz = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    return os.path.join(raiz, relativo)

# Tema e paleta de cores (Cyberpunk/Medieval)
ctk.set_appearance_mode("dark")
COR_FUNDO = "#0b0c10"
COR_CARD = "#14161f"
COR_BORDA = "#2a2d3d"
COR_OURO = "#d4af37"
COR_CARMESIM = "#e11d48"
COR_CARMESIM_HOVER = "#be123c"
COR_TEXTO = "#e2e8f0"
COR_TEXTO_SUAVE = "#64748b"

# Taxas em Denares (Đ)
TAXAS = {
    "Krona de Ouro": 200.0,
    "Krona de Prata": 10.0,
    "Xelim": 1.0,
    "Cobre": 0.10,
}

# Decompõe Denares nas moedas físicas para o menor troco possível
def decompor_denar_em_kronas(valor_denar):
    sobra = round(valor_denar, 2)
    ouros = int(sobra // 200.0)
    sobra = round(sobra % 200.0, 2)
    pratas = int(sobra // 10.0)
    sobra = round(sobra % 10.0, 2)
    xelins = int(sobra // 1.0)
    sobra = round(sobra % 1.0, 2)
    cobres = int(round(sobra / 0.10))
    
    itens = []
    if ouros > 0: itens.append(f"{ouros} Kr Ouro")
    if pratas > 0: itens.append(f"{pratas} Kr Prata")
    if xelins > 0: itens.append(f"{xelins} Xelim(ns)")
    if cobres > 0: itens.append(f"{cobres} Cobre(s)")
    return "  +  ".join(itens) if itens else "0.00 Moedas"

# Lógica principal acionada ao clicar ou apertar Enter
def converter(event=None):
    entrada_raw = campo_valor.get().strip().replace(",", ".")
    try:
        valor = float(entrada_raw)
        if valor < 0: raise ValueError
    except ValueError:
        label_resultado.configure(text="[ ERRO: VALOR INVÁLIDO ]", text_color=COR_CARMESIM, font=("Consolas", 12, "bold"))
        return

    sentido = seletor_sentido.get()

    if sentido == "KRONA ➔ DENAR":
        moeda = menu_moeda.get()
        resultado = valor * TAXAS[moeda]
        label_resultado.configure(text=f"Đ {resultado:,.2f}", text_color=COR_CARMESIM, font=("Consolas", 22, "bold"))
    elif sentido == "DENAR ➔ TROCO":
        troco_str = decompor_denar_em_kronas(valor)
        label_resultado.configure(text=troco_str, text_color=COR_OURO, font=("Consolas", 13, "bold"))
    else:  # DENAR ➔ MATRIZ
        ouro, prata, xelim, cobre = valor / 200.0, valor / 10.0, valor / 1.0, valor / 0.10
        texto = f"OURO: {ouro:,.2f}   |   PRATA: {prata:,.2f}\nXELIM: {xelim:,.2f}   |   COBRE: {cobre:,.2f}"
        label_resultado.configure(text=texto, text_color=COR_OURO, font=("Consolas", 12, "bold"))

# Alterna exibição do menu de moedas e limpa resultado
def atualizar_visibilidade(escolha):
    if escolha == "KRONA ➔ DENAR":
        menu_moeda.pack(before=campo_valor, pady=(10, 6), padx=20, fill="x")
    else:
        menu_moeda.pack_forget()
    label_resultado.configure(text="---", text_color=COR_TEXTO_SUAVE, font=("Consolas", 16))

# Janela principal
janela = ctk.CTk()
janela.title("KRODEN // TERMINAL DE CÂMBIO")
janela.geometry("480x500")
janela.resizable(False, False)
janela.configure(fg_color=COR_FUNDO)

# Carrega o ícone se existir
caminho_ico = caminho_recurso(os.path.join("assets", "icone.ico"))
if os.path.exists(caminho_ico):
    janela.iconbitmap(caminho_ico)

janela.bind("<Return>", converter)

# Cabeçalho
ctk.CTkLabel(janela, text="❖  K R O D E N  ❖", font=("Consolas", 22, "bold"), text_color=COR_OURO).pack(pady=(18, 2))
ctk.CTkLabel(janela, text="PROTOCOLO DE CÂMBIO  //  FRONTEIRA", font=("Consolas", 11), text_color=COR_TEXTO_SUAVE).pack(pady=(0, 12))

# Card central
card = ctk.CTkFrame(janela, fg_color=COR_CARD, border_width=1, border_color=COR_BORDA, corner_radius=8)
card.pack(padx=20, pady=5, fill="both", expand=True)

# Seletor de modo
seletor_sentido = ctk.CTkSegmentedButton(
    card,
    values=["KRONA ➔ DENAR", "DENAR ➔ TROCO", "DENAR ➔ MATRIZ"],
    command=atualizar_visibilidade,
    font=("Consolas", 11, "bold"),
    fg_color=COR_FUNDO,
    selected_color=COR_CARMESIM,
    selected_hover_color=COR_CARMESIM_HOVER,
    unselected_color=COR_FUNDO,
    unselected_hover_color="#1e2230",
    text_color=COR_TEXTO,
    corner_radius=6,
)
seletor_sentido.set("KRONA ➔ DENAR")
seletor_sentido.pack(pady=(14, 8), padx=14, fill="x")

# Dropdown de moedas
menu_moeda = ctk.CTkOptionMenu(
    card,
    values=["Krona de Ouro", "Krona de Prata", "Xelim", "Cobre"],
    font=("Consolas", 13),
    fg_color=COR_FUNDO,
    button_color=COR_BORDA,
    button_hover_color=COR_OURO,
    dropdown_fg_color=COR_CARD,
    dropdown_hover_color=COR_CARMESIM,
    text_color=COR_OURO,
    corner_radius=6,
)
menu_moeda.set("Krona de Prata")
menu_moeda.pack(pady=(10, 6), padx=20, fill="x")

# Campo de entrada
campo_valor = ctk.CTkEntry(
    card,
    placeholder_text="0.00",
    font=("Consolas", 16),
    justify="center",
    fg_color=COR_FUNDO,
    border_color=COR_BORDA,
    border_width=1,
    text_color=COR_TEXTO,
    height=40,
    corner_radius=6,
)
campo_valor.pack(pady=10, padx=20, fill="x")

# Botão de execução
ctk.CTkButton(
    card,
    text="EXECUTAR CONVERSÃO",
    command=converter,
    font=("Consolas", 13, "bold"),
    fg_color=COR_CARMESIM,
    hover_color=COR_CARMESIM_HOVER,
    text_color="#ffffff",
    height=40,
    corner_radius=6,
).pack(pady=(6, 12), padx=20, fill="x")

# Linha e Visor de Resultado
ctk.CTkFrame(card, height=1, fg_color=COR_BORDA).pack(padx=20, fill="x")
label_resultado = ctk.CTkLabel(card, text="---", font=("Consolas", 16), text_color=COR_TEXTO_SUAVE, wraplength=380)
label_resultado.pack(pady=16)

# Rodapé
ctk.CTkLabel(janela, text="1 KR OURO = Đ 200  •  1 KR PRATA = Đ 10  •  XELIM = Đ 1  •  COBRE = Đ 0.10", font=("Consolas", 9), text_color=COR_TEXTO_SUAVE).pack(pady=(8, 12))

janela.mainloop()