import flet as ft

def main(page: ft.Page):
    # Variável com a imagem certa
    imagem_correta = "Rapunzel"
    page.bgcolor = "#8698FF"
    
    # Texto para feedback
    mensagem = ft.Text(
        f"Qual é a {imagem_correta}",
        text_align=ft.TextAlign.CENTER,
        size=20,
        height=50
    )

    # Função Jogar
    def jogar(e):
        imagem_selecionada = e.control.content.value
        if imagem_selecionada == imagem_correta:
            e.control.bgcolor = ft.Colors.BLUE_200
            e.control.image.opacity = 0.3
            e.control.content.value = "😁"
            e.control.content.size = 40
            mensagem.value = "Parabéns! Você acertou."
        else:
            e.control.bgcolor = ft.Colors.YELLOW_200
            e.control.image.opacity = 0.3
            e.control.content.value = "🥺"
            e.control.content.size = 40
            mensagem.value = f"Ops! Não é a {imagem_correta}. Tente de novo..."
        
        container_cinderela.on_click = None
        container_Rapunzel.on_click = None

        btn_jogar_novamente.visible = True

        page.update()
    
    # Função Jogar Novamente
    def jogar_novamente(e):
        btn_jogar_novamente.visible = False
        mensagem.value = f"Clique na princesa {imagem_correta}"

        container_cinderela.image.opacity = 1.0
        container_cinderela.on_click = jogar
        container_cinderela.content.size = 0
        container_cinderela.content.value = "cinderela"

        container_Rapunzel.image.opacity = 1.0
        container_Rapunzel.on_click = jogar
        container_Rapunzel.content.size = 0
        container_Rapunzel.content.value = "Rapunzel"
        
        page.update()

    # Container GATO
    container_cinderela = ft.Container(
        content=ft.Text(
            "Cinderela",
            size=0
        ),
        image=ft.DecorationImage(
            src="imagens/cinderela.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Container Rapunzel
    container_Rapunzel = ft.Container(
        content=ft.Text(
            "Rapunzel",
            size=0
        ),
        image=ft.DecorationImage(
            src="imagens/Rapunzel.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Botão "Jogar Novamente"
    btn_jogar_novamente = ft.Button(
        "Jogar Novamente",
        visible=False,
        on_click=jogar_novamente
    )

    page.add(
        ft.Column(
            [
                ft.Text(
                    "Selecione a imagem certa",
                    size=24,
                    weight="bold"
                ),
                mensagem,
                ft.Row(
                    [
                        container_cinderela,
                        container_Rapunzel
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                btn_jogar_novamente
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )

ft.run(main)