import flet as ft

def main(page: ft.Page):
    page.title = "Cookie clicker"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    def plus_click(e):
        inputText.value = str(int(inputText.value) + 1)
        
        if (int(inputText.value)) > 20:
            messageText.value = "Very Well"
        elif (int(inputText.value)) > 10:
            messageText.value = "Your good"
        elif (int(inputText.value)) > 5:
            messageText.value = "Good start"
            
    def reset_click(e):
        inputText.value = 0

    button1 = ft.Button(content="Reset", on_click=reset_click)
    resultText = ft.Text(value="Click this to start over")
    inputText = ft.Text(value="0", text_align=ft.TextAlign.RIGHT, width=50)
    messageText = ft.Text(value="Nothing")

    page.add(button1, resultText, messageText,
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[ 
                ft.IconButton(ft.Icons.ADD, on_click=plus_click),
                inputText,
            ],
        )
    )

ft.run(main)