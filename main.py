import customtkinter as ctk
import os
import sys

def caminho_recurso(relativo):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relativo)
    return os.path.join(os.path.abspath("."), relativo)


# Configuração base
ctk.set_appearance_mode("dark")

# Paleta Cyberpunk + Medieval Minimalista
COR_FUNDO = "#0b0c10"       # Preto carvão profundo
COR_CARD = "#14161f"        # Cinza escuro metálico para os painéis
COR_BORDA = "#2a2d3d"       # Borda sutil tecnológica
COR_OURO = "#d4af37"        # Dourado medieval (Krona)
COR_CARMESIM = "#e11d48"    # Vermelho neon/Yaksha (Denar)
COR_CARMESIM_HOVER = "#be123c"
COR_TEXTO = "#e2e8f0"       # Branco gelo limpo
COR_TEXTO_SUAVE = "#64748b" # Cinza discreto

TAXAS = {
    "Krona de Ouro": 200.0,
    "Krona de Prata": 10.0,
    "Xelim": 1.0,
    "Cobre": 0.10,
}


def converter(event=None):
    entrada = campo_valor.get().strip().replace(",", ".")

    if not entrada.replace(".", "", 1).isdigit():
        label_resultado.configure(text="[ ERRO: VALOR INVÁLIDO ]", text_color=COR_CARMESIM)
        return

    valor = float(entrada)
    sentido = seletor_sentido.get()

    if sentido == "KRONA  ➔  DENAR":
        moeda = menu_moeda.get()
        multiplicador = TAXAS[moeda]
        resultado = valor * multiplicador
        label_resultado.configure(
            text=f"Đ {resultado:,.2f}",
            text_color=COR_CARMESIM,
            font=("Consolas", 24, "bold"),
        )
    else:
        ouro = valor / 200.0
        prata = valor / 10.0
        xelim = valor / 1.0
        cobre = valor / 0.10
        texto = (
            f"OURO: {ouro:,.2f}   |   PRATA: {prata:,.2f}\n"
            f"XELIM: {xelim:,.2f}   |   COBRE: {cobre:,.2f}"
        )
        label_resultado.configure(
            text=texto,
            text_color=COR_OURO,
            font=("Consolas", 14, "bold"),
        )


def atualizar_visibilidade(escolha):
    if escolha == "KRONA  ➔  DENAR":
        menu_moeda.pack(pady=(12, 6), padx=20, fill="x")
    else:
        menu_moeda.pack_forget()
    label_resultado.configure(text="---", text_color=COR_TEXTO_SUAVE, font=("Consolas", 18))


# Janela Principal
janela = ctk.CTk()
janela.title("KRODEN // TERMINAL DE CÂMBIO")
janela.iconbitmap(caminho_recurso("icone.ico"))
janela.geometry("440x430")
janela.resizable(False, False)
janela.configure(fg_color=COR_FUNDO)

# Permite apertar ENTER no teclado para converter direto
janela.bind("<Return>", converter)

# Cabeçalho Minimalista
titulo = ctk.CTkLabel(
    janela,
    text="❖  K R O D E N  ❖",
    font=("Consolas", 22, "bold"),
    text_color=COR_OURO,
)
titulo.pack(pady=(22, 2))

subtitulo = ctk.CTkLabel(
    janela,
    text="PROTOCOLO DE CÂMBIO  //  FRONTEIRA",
    font=("Consolas", 11),
    text_color=COR_TEXTO_SUAVE,
)
subtitulo.pack(pady=(0, 16))

# Cartão Central (Painel Cyberpunk/Medieval)
card = ctk.CTkFrame(
    janela,
    fg_color=COR_CARD,
    border_width=1,
    border_color=COR_BORDA,
    corner_radius=8,
)
card.pack(padx=28, pady=5, fill="both", expand=True)

# Seletor de Sentido
seletor_sentido = ctk.CTkSegmentedButton(
    card,
    values=["KRONA  ➔  DENAR", "DENAR  ➔  KRONA"],
    command=atualizar_visibilidade,
    font=("Consolas", 12, "bold"),
    fg_color=COR_FUNDO,
    selected_color=COR_CARMESIM,
    selected_hover_color=COR_CARMESIM_HOVER,
    unselected_color=COR_FUNDO,
    unselected_hover_color="#1e2230",
    text_color=COR_TEXTO,
    corner_radius=6,
)
seletor_sentido.set("KRONA  ➔  DENAR")
seletor_sentido.pack(pady=(18, 8), padx=20, fill="x")

# Menu de Moeda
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
menu_moeda.pack(pady=(12, 6), padx=20, fill="x")

# Campo de Entrada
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

# Botão Principal
botao = ctk.CTkButton(
    card,
    text="EXECUTAR CONVERSÃO",
    command=converter,
    font=("Consolas", 13, "bold"),
    fg_color=COR_CARMESIM,
    hover_color=COR_CARMESIM_HOVER,
    text_color="#ffffff",
    height=40,
    corner_radius=6,
)
botao.pack(pady=(6, 14), padx=20, fill="x")

# Divisor fino
linha = ctk.CTkFrame(card, height=1, fg_color=COR_BORDA)
linha.pack(padx=20, fill="x")

# Visor de Resultado
label_resultado = ctk.CTkLabel(
    card,
    text="---",
    font=("Consolas", 18),
    text_color=COR_TEXTO_SUAVE,
)
label_resultado.pack(pady=16)

# Rodapé discreto
rodape = ctk.CTkLabel(
    janela,
    text="1 KR OURO = Đ 200  •  1 KR PRATA = Đ 10",
    font=("Consolas", 10),
    text_color=COR_TEXTO_SUAVE,
)
rodape.pack(pady=(8, 12))

janela.mainloop()
