import flet as ft

def main(page: ft.Page):

    def cambiarTexto(e):
        nombre = writingSpace.value
        resultText.value = f"Hola, {nombre}"

        page.update()
    
    page. theme_mode = "LIGHT"

    writingSpace = ft.TextField(hint_text="Pon tu nombre aqui")
    button1 = ft.Button(content="Presioname", on_click=cambiarTexto)
    resultText = ft.Text(value="Hola, ")

    page.add(writingSpace, button1, resultText)

ft.app(target=main)