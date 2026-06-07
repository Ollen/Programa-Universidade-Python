import random
import flet as ft

def main(page: ft.Page):
    page.title = "KILUANJE - Gestão de Energia"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 1100
    page.window_height = 750
    page.window_resizable = False
    
    # Configuração da pasta de arquivos estáticos para a imagem
    page.assets_dir = "assets"
    
    # --- PALETA DE CORES ---
    BG_COLOR = "#111827"        
    CARD_COLOR = "#1F2937"      
    PRIMARY = "#F59E0B"         
    ACCENT = "#10B981"          
    TEXT_MAIN = "#F9FAFB"       
    TEXT_MUTED = "#9CA3AF"      

    # --- LISTA DE FRASES ALEATÓRIAS (ENDE / POUPANÇA) ---
    FRASES_ENERGIA = [
        "Sabia que desligar os aparelhos em Stand-By pode reduzir até 12% da sua fatura?",
        "Evite o uso de eletrodomésticos pesados nos horários de pico (18h às 21h).",
        "A Tarifa Doméstica Social da ENDE é voltada para consumos abaixo de 200 kWh.",
        "Monitore o seu contador semanalmente para evitar transitar para o escalão mais caro.",
        "Lâmpadas LED consomem até 80% menos energia que as lâmpadas incandescentes antigas."
    ]

    # --- BANCO DE DADOS DE EQUIPAMENTOS PRESETS ---
    EQUIPAMENTOS_PRESETS = {
        "Ferro de Engomar": 1500,
        "Ar Condicionado (12000 BTU)": 1400,
        "Frigorífico / Geladeira": 250,
        "Micro-ondas": 1200,
        "Televisor LED 42'": 100,
        "Máquina de Lavar Roupa": 800,
        "Computador Desktop": 250,
        "Chuveiro Elétrico": 4500,
        "Secador de Cabelo": 1600,
        "Lâmpada Incandescente (Antiga)": 60,
        "Lâmpada LED Moderna": 9
    }

    # --- LISTA COMPLETA DE 32 DICAS DE ECONOMIA ---
    DICAS_DE_ECONOMIA = [
        "1. Substitua todas as lâmpadas incandescentes por lâmpadas LED.",
        "2. Aproveite ao máximo a luz natural abrindo cortinas durante o dia.",
        "3. Pinte as paredes internas com cores claras para refletir melhor a luz.",
        "4. Crie o hábito de desligar as lâmpadas em divisões vazias.",
        "5. Limpe as lâmpadas e luminárias regularmente; o pó reduz a luminosidade.",
        "6. Instale sensores de movimento em zonas de passagem como corredores e quintal.",
        "7. Reduza as luzes decorativas ligadas durante toda a noite.",
        "8. Mantenha os filtros do Ar Condicionado sempre limpos para não sobrecarregar o motor.",
        "9. Ao ligar o AC, mantenha todas as portas e janelas bem fechadas.",
        "10. Configure o Ar Condicionado na temperatura confortável de 23°C ou 24°C.",
        "11. Use a função 'Timer' ou 'Sleep' do AC para que ele desligue sozinho de madrugada.",
        "12. Prefira ventiladores de teto em dias de calor moderado; consomem muito menos.",
        "13. Desligue o sistema de climatização 30 minutos antes de sair do ambiente.",
        "14. Proteja a unidade exterior do AC da incidência direta do sol.",
        "15. Não abra a porta do frigorífico repetidamente sem necessidade.",
        "16. Verifique o estado das borrachas de vedação da porta da geladeira constantemente.",
        "17. Nunca coloque alimentos ainda quentes dentro do frigorífico.",
        "18. Descongele o congelador sempre que a camada de gelo atingir 0.5 cm.",
        "19. Ajuste o termóstato do frigorífico de acordo com a estação do ano.",
        "20. Junte o máximo de roupa possível para engomar tudo de uma única vez.",
        "21. Desligue o ferro de engomar um pouco antes de terminar; ele mantém o calor.",
        "22. Utilize o micro-ondas para descongelar alimentos em vez do forno elétrico.",
        "23. Retire aparelhos como micro-ondas e cafeteiras da tomada quando viajar.",
        "24. Elimine o consumo invisível desligando televisores e boxes da tomada (Modo Stand-by).",
        "25. Use extensões com interruptor (fichas triplas) para desligar vários aparelhos de uma vez.",
        "26. Não deixe o carregador do telemóvel conectado à tomada sozinho.",
        "27. Configure o computador para entrar em modo de suspensão após 10 minutos de inatividade.",
        "28. Desligue o router Wi-Fi se for ficar fora de casa por longos períodos.",
        "29. Evite tomar banhos excessivamente longos se utilizar chuveiro elétrico.",
        "30. Prefira lavar a roupa com água fria; o aquecimento da água consome muita energia.",
        "31. Limpe regularmente o filtro da máquina de lavar para otimizar os ciclos.",
        "32. Monitore o seu contador da ENDE semanalmente para detetar fugas ou picos anormais."
    ]

    # --- BANCO DE DADOS EM MEMÓRIA ---
    user_data = {
        "nome": "Kiluanje Mende",
        "email": "kiluanje@exemplo.ao",
        "provincia": "Luanda",
        "contrato": "Pós-Pago (Doméstico Geral)",
        "meta_kwh": 300,
        "consumos": [
            {"mes": "Jan", "kwh": 250, "gasto": 6250},
            {"mes": "Fev", "kwh": 280, "gasto": 7000},
            {"mes": "Mar", "kwh": 310, "gasto": 7750},
            {"mes": "Abr", "kwh": 290, "gasto": 7250}
        ]
    }
    
    PRECO_KWH = 25.0  
    TAXA_LIMPEZA = 1500.0
    Imposto_IRT = 0.10 

    # Lista globalizada para armazenar os dicionários de equipamentos adicionados
    equipamentos_simulados = []

    # --- AUXILIARES DE ESTILO ---
    def custom_input(label, icon, password=False):
        return ft.TextField(
            label=label,
            prefix_icon=icon,
            password=password,
            can_reveal_password=password,
            border_radius=12,
            border_color=PRIMARY,
            focused_border_color=ACCENT,
            label_style=ft.TextStyle(color=TEXT_MUTED),
            color=TEXT_MAIN,
            bgcolor=BG_COLOR,
            height=50
        )

    def custom_button(text, on_click, is_primary=True):
        return ft.ElevatedButton(
            text=text,
            on_click=on_click,
            style=ft.ButtonStyle(
                color=TEXT_MAIN if is_primary else PRIMARY,
                bgcolor=PRIMARY if is_primary else ft.Colors.TRANSPARENT,
                shape=ft.RoundedRectangleBorder(radius=10),
                side=ft.BorderSide(2, PRIMARY) if not is_primary else None,
                padding=20
            ),
            height=45
        )

    def mostrar_aviso(mensagem, cor=ft.Colors.RED_400):
        page.snack_bar = ft.SnackBar(
            content=ft.Text(mensagem, color=TEXT_MAIN, weight=ft.FontWeight.BOLD),
            bgcolor=cor,
            open=True
        )
        page.update()

    dashboard_content = ft.Container(expand=True, padding=20)

    def mudar_sub_tela(e):
        for item in sidebar.controls:
            if isinstance(item, ft.Container) and item.data is not None:
                item.bgcolor = ft.Colors.TRANSPARENT
                item.content.controls[0].color = TEXT_MUTED
                item.content.controls[1].color = TEXT_MUTED
        
        e.control.bgcolor = ft.Colors.with_opacity(0.1, PRIMARY)
        e.control.content.controls[0].color = PRIMARY
        e.control.content.controls[1].color = TEXT_MAIN
        
        aba = e.control.data
        carregar_aba(aba)
        page.update()

    def carregar_aba(aba):
        dashboard_content.content = None
        
        if aba == "dashboard":
            leitura_anterior = ft.TextField(label="Leitura Anterior (kWh)", value="1050", border_radius=8, width=180)
            leitura_atual = ft.TextField(label="Leitura Atual (kWh)", value="1380", border_radius=8, width=180)
            
            lbl_kwh = ft.Text("0 kWh", size=20, color=PRIMARY, weight=ft.FontWeight.BOLD)
            lbl_total = ft.Text("0,00 Kz", size=24, color=ACCENT, weight=ft.FontWeight.BOLD)
            txt_dicas = ft.Text("", color=PRIMARY, italic=True)

            def calcular_fatura(e):
                try:
                    ant = float(leitura_anterior.value)
                    atu = float(leitura_atual.value)
                    if atu < ant:
                        lbl_total.value = "Erro: Leitura Inválida"
                        page.update()
                        return
                    
                    kwh_gastos = atu - ant
                    base_consumo = kwh_gastos * PRECO_KWH
                    total_com_taxas = base_consumo + TAXA_LIMPEZA + (base_consumo * Imposto_IRT)
                    
                    lbl_kwh.value = f"{kwh_gastos} kWh"
                    lbl_total.value = f"{total_com_taxas:,.2f} Kz".replace(",", "X").replace(".", ",").replace("X", ".")
                    
                    if kwh_gastos > user_data["meta_kwh"]:
                        txt_dicas.value = "⚠️ Alerta de Alto Consumo! Desligue o AC nos quartos vazios e consulte o menu de Dicas."
                    else:
                        txt_dicas.value = "🎉 Parabéns! O seu consumo está dentro da meta estipulada."
                    
                    page.update()
                except ValueError:
                    pass

            grafico_rows = []
            for c in user_data["consumos"]:
                altura_barra = (c["kwh"] / 400) * 150
                grafico_rows.append(
                    ft.Column([
                        ft.Text(f"{c['kwh']}kWh", size=10, color=TEXT_MUTED),
                        ft.Container(width=35, height=altura_barra, bgcolor=PRIMARY, border_radius=ft.border_radius.vertical(top=5)),
                        ft.Text(c["mes"], size=12, color=TEXT_MAIN)
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, alignment=ft.MainAxisAlignment.END)
                )

            dashboard_content.content = ft.Column([
                ft.Text(f"Olá, {user_data['nome']} 👋", size=26, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.Text(f"Parceiro ENDE | {user_data['contrato']} - {user_data['provincia']}", color=TEXT_MUTED),
                ft.Divider(height=20, color=ft.Colors.with_opacity(0.1, TEXT_MUTED)),
                
                ft.Row([
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Simulador de Fatura Digital", size=18, weight=ft.FontWeight.BOLD),
                            ft.Row([leitura_anterior, lectura_atual if 'lectura_atual' in locals() else leitura_atual], spacing=15),
                            custom_button("Calcular Consumo Estimado", on_click=calcular_fatura),
                            ft.Divider(color=ft.Colors.with_opacity(0.1, TEXT_MUTED)),
                            ft.Row([ft.Text("Consumo:"), lbl_kwh], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                            ft.Row([ft.Text("Total Estimado (c/ Taxas):"), lbl_total], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                            txt_dicas
                        ], spacing=12),
                        bgcolor=CARD_COLOR, padding=20, border_radius=15, expand=True, height=360
                    ),
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Histórico de Consumo Recente", size=18, weight=ft.FontWeight.BOLD),
                            ft.Container(
                                content=ft.Row(grafico_rows, alignment=ft.MainAxisAlignment.SPACE_AROUND, vertical_alignment=ft.CrossAxisAlignment.END),
                                height=180, alignment=ft.alignment.bottom_center
                            ),
                            ft.Text("*Valores calculados com base na tarifa doméstica geral.", size=11, color=TEXT_MUTED)
                        ], spacing=15),
                        bgcolor=CARD_COLOR, padding=20, border_radius=15, expand=True, height=360
                    )
                ], spacing=20),
            ], spacing=15, scroll=ft.ScrollMode.AUTO)

        elif aba == "calc_equip":
            dropdown_equip = ft.Dropdown(
                label="Selecione o Eletrodoméstico",
                options=[ft.dropdown.Option(name) for name in EQUIPAMENTOS_PRESETS.keys()],
                border_color=PRIMARY,
                width=300
            )
            tf_horas = ft.TextField(label="Horas de Uso/Dia", value="1", width=120, border_color=PRIMARY)
            lista_adicionados = ft.ListView(expand=True, spacing=5, height=150)
            
            lbl_res_dia = ft.Text("0,00 kWh (0,00 Kz)", size=16, color=PRIMARY, weight=ft.FontWeight.BOLD)
            lbl_res_mes = ft.Text("0,00 kWh (0,00 Kz)", size=16, color=ACCENT, weight=ft.FontWeight.BOLD)
            lbl_res_ano = ft.Text("0,00 kWh (0,00 Kz)", size=16, color=TEXT_MAIN, weight=ft.FontWeight.BOLD)
            
            def adicionar_item_simul(e):
                if not dropdown_equip.value or not tf_horas.value:
                    mostrar_aviso("Selecione um equipamento e insira as horas de uso.")
                    return
                try:
                    horas = float(tf_horas.value)
                    if horas <= 0 or horas > 24:
                        mostrar_aviso("As horas diárias devem estar entre 1 e 24.")
                        return
                    
                    nome = dropdown_equip.value
                    potencia = EQUIPAMENTOS_PRESETS[nome]
                    equipamentos_simulados.append({"nome": nome, "watts": potencia, "horas": horas})
                    
                    lista_adicionados.controls.append(
                        ft.ListTile(
                            leading=ft.Icon(ft.Icons.ELECTRICAL_SERVICES, color=PRIMARY),
                            title=ft.Text(f"{nome} ({potencia}W)"),
                            subtitle=ft.Text(f"Utilizado por {horas} horas/dia")
                        )
                    )
                    page.update()
                except ValueError:
                    mostrar_aviso("Insira um número válido para as horas.")

            def processar_calculo_total(e):
                # CORRIGIDO: Agora aponta corretamente para a lista correta 'equipamentos_simulados'
                if not equipamentos_simulados:
                    mostrar_aviso("Adicione pelo menos um equipamento para efetuar o cálculo.")
                    return
                
                total_kwh_dia = 0.0
                for item in equipamentos_simulados:
                    total_kwh_dia += (item["watts"] * item["horas"]) / 1000.0
                
                total_kwh_mes = total_kwh_dia * 30
                total_kwh_ano = total_kwh_dia * 365
                
                custo_dia = total_kwh_dia * PRECO_KWH
                custo_mes = total_kwh_mes * PRECO_KWH
                custo_ano = total_kwh_ano * PRECO_KWH
                
                # Atualização rigorosa dos textos de interface
                lbl_res_dia.value = f"{total_kwh_dia:.2f} kWh (~ {custo_dia:,.2f} Kz)".replace(",", "X").replace(".", ",").replace("X", ".")
                lbl_res_mes.value = f"{total_kwh_mes:.2f} kWh (~ {custo_mes:,.2f} Kz)".replace(",", "X").replace(".", ",").replace("X", ".")
                lbl_res_ano.value = f"{total_kwh_ano:.2f} kWh (~ {custo_ano:,.2f} Kz)".replace(",", "X").replace(".", ",").replace("X", ".")
                page.update()

            def limpar_simulacao(e):
                equipamentos_simulados.clear()
                lista_adicionados.controls.clear()
                lbl_res_dia.value = "0,00 kWh (0,00 Kz)"
                lbl_res_mes.value = "0,00 kWh (0,00 Kz)"
                lbl_res_ano.value = "0,00 kWh (0,00 Kz)"
                page.update()

            dashboard_content.content = ft.Column([
                ft.Text("Calcular Consumo de Equipamentos Domésticos", size=24, weight=ft.FontWeight.BOLD),
                ft.Text("Simule o impacto individual ou combinado de eletrodomésticos na sua rede elétrica.", color=TEXT_MUTED),
                
                ft.Container(
                    content=ft.Column([
                        ft.Row([dropdown_equip, tf_horas, custom_button("Adicionar", on_click=adicionar_item_simul)], spacing=15),
                        ft.Divider(color=ft.Colors.with_opacity(0.1, TEXT_MUTED)),
                        ft.Text("Equipamentos na residência atual:", weight=ft.FontWeight.BOLD),
                        lista_adicionados,
                        ft.Row([
                            custom_button("Calcular Gasto Total", on_click=processar_calculo_total),
                            ft.TextButton("Limpar Lista", on_click=limpar_simulacao, style=ft.ButtonStyle(color=ft.Colors.RED_400))
                        ])
                    ]), bgcolor=CARD_COLOR, border_radius=12, padding=20
                ),
                
                ft.Container(
                    content=ft.Column([
                        ft.Text("Projeção Estatística Aproximada (Tensão Base de Rede: 220V Linha Geral)", size=14, color=TEXT_MUTED, italic=True),
                        ft.Row([ft.Text("Gasto Diário estimado:"), lbl_res_dia], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Row([ft.Text("Gasto Mês estimado:"), lbl_res_mes], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Row([ft.Text("Gasto Ano estimado:"), lbl_res_ano], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ], spacing=10), bgcolor=CARD_COLOR, border_radius=12, padding=20
                )
            ], spacing=15, scroll=ft.ScrollMode.AUTO)

        elif aba == "dicas":
            lista_dicas_widgets = []
            for dica in DICAS_DE_ECONOMIA:
                lista_dicas_widgets.append(
                    ft.Container(
                        content=ft.Text(dica, color=TEXT_MAIN, size=14),
                        padding=10,
                        bgcolor=BG_COLOR,
                        border_radius=8,
                        border=ft.border.all(1, ft.Colors.with_opacity(0.1, PRIMARY))
                    )
                )

            dashboard_content.content = ft.Column([
                ft.Text("Guia Prático: 32 Dicas de Eficiência Energética", size=24, weight=ft.FontWeight.BOLD),
                ft.Text("Siga estes conselhos estruturados para conter o avanço do ponteiro do seu contador.", color=TEXT_MUTED),
                ft.Container(
                    content=ft.Column(lista_dicas_widgets, spacing=8),
                    bgcolor=CARD_COLOR, border_radius=12, padding=20
                )
            ], spacing=15, scroll=ft.ScrollMode.AUTO)

        elif aba == "feedback":
            tf_assunto = custom_input("Assunto da Reclamação / Sugestão", ft.Icons.SUBTITLES)
            tf_mensagem = ft.TextField(
                label="Descreva detalhadamente o ocorrido...",
                multiline=True,
                min_lines=4,
                max_lines=6,
                border_color=PRIMARY,
                focused_border_color=ACCENT,
                color=TEXT_MAIN,
                bgcolor=BG_COLOR,
                border_radius=12
            )
            
            def submeter_feedback(e):
                if not tf_assunto.value or not tf_mensagem.value:
                    mostrar_aviso("Por favor, preencha o assunto e o corpo da mensagem.")
                    return
                
                mostrar_aviso(f"Reclamação enviada! A resposta será remetida para: {user_data['email']}", ACCENT)
                tf_assunto.value = ""
                tf_mensagem.value = ""
                page.update()

            dashboard_content.content = ft.Column([
                ft.Text("Canal Direto de Feedback & Reclamações", size=24, weight=ft.FontWeight.BOLD),
                ft.Text("Problemas com picos de tensão ou faturas divergentes da ENDE? Reporte aqui.", color=TEXT_MUTED),
                ft.Container(
                    content=ft.Column([
                        tf_assunto,
                        ft.Container(height=5),
                        tf_mensagem,
                        ft.Container(height=5),
                        custom_button("Submeter Reclamação Oficial", on_click=submeter_feedback)
                    ], spacing=12), bgcolor=CARD_COLOR, border_radius=12, padding=20
                )
            ], spacing=12)

        elif aba == "perfil":
            dashboard_content.content = ft.Column([
                ft.Text("Meu Perfil de Consumidor", size=24, weight=ft.FontWeight.BOLD),
                ft.Container(
                    content=ft.Column([
                        ft.ListTile(leading=ft.Icon(ft.Icons.PERSON, color=PRIMARY), title=ft.Text("Nome Completo"), subtitle=ft.Text(user_data["nome"])),
                        ft.ListTile(leading=ft.Icon(ft.Icons.EMAIL, color=PRIMARY), title=ft.Text("Correio Eletrónico"), subtitle=ft.Text(user_data["email"])),
                        ft.ListTile(leading=ft.Icon(ft.Icons.LOCATION_ON, color=PRIMARY), title=ft.Text("Localização / Província"), subtitle=ft.Text(user_data["provincia"])),
                        ft.ListTile(leading=ft.Icon(ft.Icons.ELECTRIC_BOLT, color=PRIMARY), title=ft.Text("Tipo de Contrato Comercial"), subtitle=ft.Text(user_data["contrato"])),
                    ]), bgcolor=CARD_COLOR, border_radius=12, padding=10
                )
            ], spacing=20)

        elif aba == "metas":
            t_meta = ft.TextField(label="Meta Mensal (kWh)", value=str(user_data["meta_kwh"]), border_radius=8, width=200)
            def salvar_meta(e):
                user_data["meta_kwh"] = int(t_meta.value)
                mostrar_aviso("Meta de eficiência energética atualizada!", ACCENT)

            dashboard_content.content = ft.Column([
                ft.Text("Estabelecer Metas de Poupança", size=24, weight=ft.FontWeight.BOLD),
                ft.Container(
                    content=ft.Column([
                        ft.Text("Defina o limite de kWh que pretende consumir este mês."),
                        t_meta,
                        custom_button("Salvar Meta de Consumo", on_click=salvar_meta)
                    ], spacing=15), bgcolor=CARD_COLOR, border_radius=12, padding=20
                )
            ], spacing=20)

        elif aba == "definicoes":
            dashboard_content.content = ft.Column([
                ft.Text("Definições do Sistema", size=24, weight=ft.FontWeight.BOLD),
                ft.Container(
                    content=ft.Column([
                        ft.Switch(label="Notificações de pico de consumo (SMS)", value=True, active_color=PRIMARY),
                        ft.Switch(label="Sincronização em tempo real com contador inteligente", value=False, active_color=PRIMARY),
                        ft.Switch(label="Modo Alta Poupança de Tela (OLED)", value=True, active_color=PRIMARY),
                    ], spacing=15), bgcolor=CARD_COLOR, border_radius=12, padding=20
                )
            ], spacing=20)

        elif aba == "sobre":
            dashboard_content.content = ft.Column([
                ft.Text("Sobre o aplicativo", size=24, weight=ft.FontWeight.BOLD),
                ft.Container(
                    content=ft.Column([
                        ft.Text("Versão 1.2.0 - Engenharia de Software Aplicada", weight=ft.FontWeight.BOLD),
                        ft.Text("Este aplicativo foi desenvolvido com o propósito de mitigar o impacto financeiro surpresa das faturas pós-pagas emitidas pela ENDE em Angola."),
                        ft.Text("© 2026 Todos os direitos reservados.", color=TEXT_MUTED, size=12)
                    ], spacing=12), bgcolor=CARD_COLOR, border_radius=12, padding=20
                )
            ], spacing=20)
        
        page.update()

    # --- MENU LATERAL (SIDEBAR) ---
    def sidebar_item(icon, text, data_id):
        return ft.Container(
            content=ft.Row([ft.Icon(icon, color=TEXT_MUTED), ft.Text(text, color=TEXT_MUTED, weight=ft.FontWeight.W_500)], spacing=15),
            padding=10,
            border_radius=10,
            on_click=mudar_sub_tela,
            data=data_id,
            animate=200 
        )

    sidebar = ft.Column([
        ft.Text("KILUANJE", size=22, weight=ft.FontWeight.BOLD, color=PRIMARY),
        ft.Text("Gestão de Energia", size=12, color=TEXT_MUTED),
        ft.Container(height=15),
        
        sidebar_item(ft.Icons.DASHBOARD, "Dashboard", "dashboard"), 
        sidebar_item(ft.Icons.CALCULATE, "Calcular Equipamentos", "calc_equip"),
        sidebar_item(ft.Icons.LIGHTBULB, "Dicas de Poupança", "dicas"),
        sidebar_item(ft.Icons.FEEDBACK, "Feedback / Reclamações", "feedback"),
        sidebar_item(ft.Icons.PERSON, "Perfil", "perfil"),
        sidebar_item(ft.Icons.TRACK_CHANGES, "Estabelecer Metas", "metas"),
        sidebar_item(ft.Icons.SETTINGS, "Definições", "definicoes"),
        sidebar_item(ft.Icons.INFO, "Sobre", "sobre"),
        
        ft.Container(expand=True),
        ft.IconButton(icon=ft.Icons.LOGOUT, icon_color=ft.Colors.RED_400, tooltip="Sair do Sistema", on_click=lambda _: page.go("/login"))
    ], spacing=3, expand=True)

    # --- GERENCIADOR DE ROTAS ---
    def route_change(e):
        page.views.clear()
        
        # 1. TELA DE LOGIN
        if page.route == "/" or page.route == "/login":
            tf_email_login = custom_input("E-mail corporativo ou residencial", ft.Icons.EMAIL)
            tf_senha_login = custom_input("Palavra-passe", ft.Icons.LOCK, password=True)
            
            def validar_e_entrar(evt):
                if not tf_email_login.value or not tf_senha_login.value:
                    mostrar_aviso("Por favor, preencha todos os campos de login.")
                    return
                if "@" not in tf_email_login.value:
                    mostrar_aviso("Introduza um formato de correio eletrónico válido.")
                    return
                page.go("/dashboard")

            page.views.append(
                ft.View(
                    "/login",
                    [
                        ft.Container(
                            content=ft.Row([
                                # Painel Esquerdo
                                ft.Container(
                                    content=ft.Stack([
                                        ft.Container(
                                            content=ft.Image(
                                                src="energia.jpg",
                                                fit=ft.ImageFit.COVER,
                                                opacity=0.12,
                                            ),
                                            alignment=ft.alignment.center,
                                            expand=True
                                        ),
                                        ft.Container(
                                            content=ft.Column([
                                                ft.Text("Evite Surpresas com a Fatura da ENDE", size=28, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                                ft.Text(random.choice(FRASES_ENERGIA), color=PRIMARY, size=15, weight=ft.FontWeight.W_500),
                                            ], alignment=ft.MainAxisAlignment.CENTER, spacing=15),
                                            padding=40
                                        )
                                    ]),
                                    bgcolor=CARD_COLOR, expand=True
                                ),
                                # Painel Direito
                                ft.Container(
                                    content=ft.Column([
                                        ft.Text("KILUANJE", size=28, weight=ft.FontWeight.BOLD, color=PRIMARY, text_align=ft.TextAlign.CENTER),
                                        ft.Text("Iniciar Sessão", size=16, color=TEXT_MUTED),
                                        ft.Container(height=10),
                                        tf_email_login,
                                        tf_senha_login,
                                        ft.Container(
                                            content=ft.TextButton("Esqueci a minha senha", style=ft.ButtonStyle(color=TEXT_MUTED), on_click=lambda _: page.go("/recuperar")),
                                            alignment=ft.alignment.center_right
                                        ),
                                        ft.Container(height=10),
                                        custom_button("Entrar no Sistema", on_click=validar_e_entrar),
                                        ft.Row([
                                            ft.Text("Não tem conta?", color=TEXT_MUTED),
                                            ft.TextButton("Criar Conta", on_click=lambda _: page.go("/cadastro"))
                                        ], alignment=ft.MainAxisAlignment.CENTER)
                                    ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=15),
                                    padding=40, width=450
                                )
                            ]),
                            expand=True, bgcolor=BG_COLOR
                        )
                    ],
                    padding=0
                )
            )

        # 2. TELA DE RECUPERAÇÃO DE SENHA
        elif page.route == "/recuperar":
            tf_email_recup = custom_input("Insira o seu e-mail cadastrado", ft.Icons.MARK_EMAIL_UNREAD)
            
            def enviar_recuperacao(evt):
                if not tf_email_recup.value:
                    mostrar_aviso("O campo de e-mail de recuperação não pode estar vazio.")
                    return
                if "@" not in tf_email_recup.value:
                    mostrar_aviso("Por favor, introduza um e-mail estruturalmente válido.")
                    return
                
                mostrar_aviso("Email de Recuperação Enviado com Sucesso!", ACCENT)
                page.go("/login")

            page.views.append(
                ft.View(
                    "/recuperar",
                    [
                        ft.Container(
                            content=ft.Column([
                                ft.Icon(ft.Icons.LOCK_RESET, size=80, color=PRIMARY),
                                ft.Text("Recuperar Palavra-Passe", size=26, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                ft.Container(
                                    content=ft.Text("Introduza o seu e-mail para enviarmos as instruções.", color=TEXT_MUTED, text_align=ft.TextAlign.CENTER),
                                    width=400
                                ),
                                ft.Container(height=10),
                                ft.Container(content=tf_email_recup, width=400),
                                ft.Container(height=10),
                                ft.Container(content=custom_button("Recuperar Acesso", on_click=enviar_recuperacao), width=400),
                                ft.TextButton("Voltar para o Login", on_click=lambda _: page.go("/login"))
                            ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=15),
                            alignment=ft.alignment.center, expand=True, bgcolor=BG_COLOR
                        )
                    ],
                    padding=0
                )
            )

        # 3. TELA DE CADASTRO
        elif page.route == "/cadastro":
            tf_nome = custom_input("Nome Completo", ft.Icons.PERSON)
            tf_email = custom_input("Correio Eletrónico", ft.Icons.EMAIL)
            tf_provincia = custom_input("Província", ft.Icons.MAP)
            tf_senha = custom_input("Escolha uma senha forte", ft.Icons.LOCK, password=True)
            
            def sketchbook_cadastro(evt):
                if not tf_nome.value or not tf_email.value or not tf_provincia.value or not tf_senha.value:
                    mostrar_aviso("Todos os campos do formulário de registo são obrigatórios.")
                    return
                if "@" not in tf_email.value:
                    mostrar_aviso("O formato do correio eletrónico inserido está incorreto.")
                    return
                
                user_data["nome"] = tf_nome.value
                user_data["email"] = tf_email.value
                user_data["provincia"] = tf_provincia.value
                mostrar_aviso("Conta registada com sucesso!", ACCENT)
                page.go("/login")

            page.views.append(
                ft.View(
                    "/cadastro",
                    [
                        ft.Container(
                            content=ft.Column([
                                ft.Icon(ft.Icons.PERSON_ADD_ROUNDED, size=70, color=PRIMARY),
                                ft.Text("Criar Nova Conta", size=26, weight=ft.FontWeight.BOLD, color=PRIMARY),
                                ft.Text("Preencha os dados contratuais para simulações precisas", color=TEXT_MUTED),
                                ft.Container(height=15),
                                ft.Container(content=tf_nome, width=420),
                                ft.Container(content=tf_email, width=420),
                                ft.Container(content=tf_provincia, width=420),
                                ft.Container(content=tf_senha, width=420),
                                ft.Container(height=10),
                                ft.Container(content=custom_button("Finalizar Registo e Voltar", on_click=sketchbook_cadastro), width=420),
                                ft.TextButton("Já tenho conta (Voltar)", on_click=lambda _: page.go("/login"))
                            ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=12),
                            alignment=ft.alignment.center, expand=True, bgcolor=BG_COLOR, padding=30
                        )
                    ],
                    padding=0
                )
            )

        # 4. TELA MAIN / DASHBOARD
        elif page.route == "/dashboard":
            carregar_aba("dashboard")
            page.views.append(
                ft.View(
                    "/dashboard",
                    [
                        ft.Row([
                            ft.Container(content=sidebar, width=260, bgcolor=CARD_COLOR, padding=25),
                            dashboard_content
                        ], expand=True)
                    ],
                    padding=0
                )
            )
            
        page.update()

    page.on_route_change = route_change
    page.go(page.route)

if __name__ == "__main__":
    ft.app(target=main)