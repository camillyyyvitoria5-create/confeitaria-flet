import json
from datetime import datetime
from pathlib import Path
import flet as ft

pasta = Path(__file__).parent
ARQUIVO_PEDIDOS = pasta / "pedidos.json"

def carregar_pedidos():
    if not ARQUIVO_PEDIDOS.exists():
        return []
    with open(ARQUIVO_PEDIDOS, encoding="utf-8") as arquivo:
        return json.load(arquivo)

def main(page: ft.Page):
    page.title = "Doce da Casa"
    page.bgcolor = ft.Colors.PINK_50
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO
    page.add(ft.Text("Doce da Casa", size=32, color=ft.Colors.PINK_800))

    with open(pasta / "produtos.json", encoding="utf-8") as arquivo:
        produtos = json.load(arquivo)

    carrinho = []
    texto_total = ft.Text("Total: R$ 0.00", size=20)
    aviso = ft.Text("")
    lista_pedidos = ft.Column()

    def comprar(e):
        carrinho.append(e.control.data)
        total = sum(doce["preco"] for doce in carrinho)
        texto_total.value = f"Total: R$ {total:.2f}"
        aviso.value = ""

    def finalizar(e):
        if not carrinho:
            aviso.value = "O carrinho está vazio."
            return

        pedidos = carregar_pedidos()
        pedidos.append({
            "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "itens": [doce["nome"] for doce in carrinho],
            "total": sum(doce["preco"] for doce in carrinho),
        })
        with open(ARQUIVO_PEDIDOS, "w", encoding="utf-8") as arquivo:
            json.dump(pedidos, arquivo, ensure_ascii=False, indent=2)

        carrinho.clear()
        texto_total.value = "Total: R$ 0.00"
        aviso.value = "Pedido salvo!"

    def ver_pedidos(e):
        lista_pedidos.controls.clear()
        for pedido in carregar_pedidos():
            itens = ", ".join(pedido["itens"])
            linha = f"{pedido['data']} | {itens} | R$ {pedido['total']:.2f}"
            lista_pedidos.controls.append(ft.Text(linha))

    for produto in produtos:
        texto = ft.Text(f"{produto['nome']} - R$ {produto['preco']:.2f}")
        botao = ft.Button("Comprar", data=produto, on_click=comprar)
        page.add(ft.Row([texto, botao]))

    page.add(texto_total)
    page.add(ft.Button("Finalizar pedido", on_click=finalizar))
    page.add(aviso)
    page.add(ft.Button("Ver pedidos", on_click=ver_pedidos))
    page.add(lista_pedidos)

ft.run(main)