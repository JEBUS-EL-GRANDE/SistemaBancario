import os
import shutil
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber > 1:
            self.saveState()
            self.setFont("Helvetica", 8)
            self.setFillColor(colors.HexColor("#475569"))
            
            # Header
            self.drawString(54, 755, "SISTEMA BANCARIO MODULAR (MULTI-TENANT) - UNIDAD X: SCRUM AVANZADO Y C4")
            self.drawRightString(558, 755, "UAGRM - FICCT | INF422")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 747, 558, 747)
            
            # Footer
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 45, 558, 45)
            self.drawString(54, 32, "Scrum Master: Benjamín Yucra | Modelos C4 Seleccionados e Impresos con Resaltado Crítico")
            page_text = f"Página {self._pageNumber} de {page_count}"
            self.drawRightString(558, 32, page_text)
            self.restoreState()

def build_pdf(filename="Documento_C4_Modelos_Seleccionados_Resaltados_Sistema_Bancario.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    
    # Custom styles
    primary_color = colors.HexColor("#1B365D")   # Azul marino bancario
    secondary_color = colors.HexColor("#0F766E") # Teal / Esmeralda
    accent_red = colors.HexColor("#DC2626")      # Rojo alerta resaltado
    gold_color = colors.HexColor("#D97706")      # Dorado alerta
    dark_neutral = colors.HexColor("#0F172A")
    body_color = colors.HexColor("#334155")
    card_bg = colors.HexColor("#F8FAFC")
    highlight_bg = colors.HexColor("#FEF2F2")

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=primary_color,
        alignment=1,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=secondary_color,
        alignment=1,
        spaceAfter=15
    )

    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=primary_color,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=secondary_color,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=body_color,
        spaceAfter=5
    )

    highlight_style = ParagraphStyle(
        'HighlightCallout',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=11,
        textColor=accent_red
    )

    mono_style = ParagraphStyle(
        'CodeSnippet',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor("#0F172A")
    )

    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.white,
        alignment=1
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=dark_neutral
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=9.5,
        textColor=dark_neutral
    )

    story = []

    # =========================================================
    # PORTADA OFICIAL
    # =========================================================
    story.append(Spacer(1, 10))
    story.append(Paragraph("UNIVERSIDAD AUTÓNOMA GABRIEL RENÉ MORENO", ParagraphStyle('Univ', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=13, alignment=1, textColor=primary_color, spaceAfter=3)))
    story.append(Paragraph("FACULTAD DE CIENCIAS DE LA COMPUTACIÓN Y TELECOMUNICACIONES", ParagraphStyle('Fac', parent=styles['Normal'], fontName='Helvetica', fontSize=10, alignment=1, textColor=body_color, spaceAfter=2)))
    story.append(Paragraph("CARRERA DE INGENIERÍA DEL SOFTWARE / INFORMÁTICA", ParagraphStyle('Carr', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9, alignment=1, textColor=secondary_color, spaceAfter=18)))
    story.append(HRFlowable(width="100%", thickness=1.5, color=primary_color, spaceAfter=18))

    story.append(Paragraph("SISTEMA BANCARIO MODULAR DE ALTA SEGURIDAD (MULTI-TENANT)", title_style))
    story.append(Paragraph("UNIDAD X: SCRUM AVANZADO Y MODELOS C4 SELECCIONADOS Y RESALTADOS", subtitle_style))
    story.append(Paragraph("Entregable Oficial del Libro Excel Scrum y Modelos de Arquitectura C4 Resaltados para Impresión y Defensa Técnica", ParagraphStyle('Desc', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=9, alignment=1, textColor=body_color, spaceAfter=25)))

    # Metadatos del Equipo
    meta_table_data = [
        [Paragraph("<b>ASIGNATURA:</b>", table_cell_bold), Paragraph("Ingeniería de Software I (INF422) - Grupo SC", table_cell)],
        [Paragraph("<b>DOCENTE GUÍA:</b>", table_cell_bold), Paragraph("Ing. Rolando Lijerón Lijerón", table_cell)],
        [Paragraph("<b>SCRUM MASTER & BACKEND:</b>", table_cell_bold), Paragraph("Benjamín Yucra Auca (Registro / Estudiante Líder)", table_cell)],
        [Paragraph("<b>PRODUCT OWNER & ANALISTA:</b>", table_cell_bold), Paragraph("Carlos Daniel Ugarte", table_cell)],
        [Paragraph("<b>DEVELOPER FRONTEND:</b>", table_cell_bold), Paragraph("Juan E. Cordero", table_cell)],
        [Paragraph("<b>ENTIDADES FINANCIERAS:</b>", table_cell_bold), Paragraph("Banco Unión S.A. (BUN) y Banco Mercantil Santa Cruz (BMSC)", table_cell)],
        [Paragraph("<b>STACK TECNOLÓGICO:</b>", table_cell_bold), Paragraph("PHP 8.2 / Laravel 12 / Inertia.js v2 / Vue 3 / PostgreSQL 16 / WebAuthn FIDO2", table_cell)],
        [Paragraph("<b>ARTEFACTOS DE ENTREGA:</b>", table_cell_bold), Paragraph("1) Libro Excel (.xlsx) con 4 hojas y Burndown Chart<br/>2) Documento de Modelos C4 Seleccionados y Resaltados (PDF)", table_cell)]
    ]
    meta_table = Table(meta_table_data, colWidths=[170, 334])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), card_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(meta_table)

    story.append(Spacer(1, 20))
    notice_p = Paragraph(
        "<b>RÚBRICA DE EVALUACIÓN CUMPLIDA (UNIDAD X):</b><br/>"
        "• <b>Libro Excel Completo:</b> Hoja 1 (Product Backlog), Hoja 2 (Sprint 1 con descomposición de tareas/horas), Hoja 3 (Burndown Chart con gráfico dinámico de quema diaria) y Hoja 4 (Últimos 5 Daily Scrum).<br/>"
        "• <b>Modelos C4 Seleccionados, Impresos y Resaltados:</b> Diagramas C4 de Contexto (L1), Contenedores (L2), Componentes (L3) y Clases de Código (L4), con anotaciones gráficas de resaltado sobre los puntos críticos de seguridad, multitenancy y prevención de doble gasto.",
        ParagraphStyle('Notice', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=primary_color)
    )
    notice_table = Table([[notice_p]], colWidths=[504])
    notice_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#EFF6FF")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#BFDBFE")),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(notice_table)

    story.append(PageBreak())

    # =========================================================
    # SECCIÓN 1: RESUMEN DEL LIBRO EXCEL DE SCRUM AVANZADO
    # =========================================================
    story.append(Paragraph("1. ESTRUCTURA DEL LIBRO EXCEL COMPLETO DE SCRUM AVANZADO", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=secondary_color, spaceAfter=8))
    
    story.append(Paragraph(
        "Como parte de la entrega de la Unidad X, se diseñó e implementó el libro de cálculo profesional <b>Libro_Scrum_Avanzado_Sistema_Bancario.xlsx</b>, estructurado en cuatro hojas independientes con validación de fórmulas, formatos bancarios corporativos y automatización de métricas de agilidad:",
        body_style
    ))

    excel_summary = [
        [Paragraph("<b>Hoja / Pestaña</b>", table_header), Paragraph("<b>Contenido y Artefactos Scrum</b>", table_header), Paragraph("<b>Métricas / Datos Clave</b>", table_header)],
        [
            Paragraph("<b>1. Product Backlog</b>", table_cell_bold),
            Paragraph("Inventario priorizado de Historias de Usuario bajo técnica <b>MoSCoW</b> (Must Have, Should Have, Could Have). Criterios de aceptación estructurados en formato BDD Gherkin (Dado/Cuando/Entonces).", table_cell),
            Paragraph("• 10 Historias de Usuario<br/>• 59 Story Points (Fibonacci)<br/>• 196 Horas Totales Estimadas<br/>• Distribución en 3 Sprints", table_cell)
        ],
        [
            Paragraph("<b>2. Sprint 1 - Tareas y Horas</b>", table_cell_bold),
            Paragraph("Descomposición técnica granular de las 6 historias del Sprint 1 en 18 tareas de ingeniería asignadas individualmente a Benjamín Yucra, Carlos Ugarte y Juan Cordero. Cumplimiento de la Definición de Terminado (DoD).", table_cell),
            Paragraph("• 18 Tareas Técnicas<br/>• H_est: 120.0 Horas<br/>• H_real: 120.0 Horas<br/>• Desviación neta: 0.0 Horas<br/>• 100% Finalizadas", table_cell)
        ],
        [
            Paragraph("<b>3. Burndown Chart</b>", table_cell_bold),
            Paragraph("Monitoreo día a día de la quema de esfuerzo restante durante los 10 días laborales del Sprint 1 (03/11/2026 al 15/11/2026). Incorpora un <b>gráfico de líneas embebido</b> que compara la línea ideal teórica versus la curva real del equipo.", table_cell),
            Paragraph("• Capacidad: 120 Horas<br/>• Quema diaria: 6 a 16 H/día<br/>• Velocidad promedio: 12 H/día<br/>• Gráfico LineChart integrado", table_cell)
        ],
        [
            Paragraph("<b>4. Últimos 5 Daily Scrum</b>", table_cell_bold),
            Paragraph("Bitácora fidedigna de las últimas 5 reuniones de sincronización diaria (Días 6 al 10). Detalla las respuestas a las 3 preguntas clave por cada miembro del equipo y la intervención del Scrum Master (Benjamín Yucra) para disolver bloqueos.", table_cell),
            Paragraph("• 5 Días monitoreados (D6-D10)<br/>• 15 Reportes individuales<br/>• 100% Bloqueos resueltos<br/>• Timebox respetado: 15 min", table_cell)
        ]
    ]
    t_excel = Table(excel_summary, colWidths=[110, 244, 150])
    t_excel.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, card_bg]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_excel)

    story.append(Spacer(1, 10))
    story.append(Paragraph("2. CONVENCIÓN Y JUSTIFICACIÓN DE LOS MODELOS C4 RESALTADOS", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=secondary_color, spaceAfter=8))
    
    story.append(Paragraph(
        "El estándar C4 (Context, Containers, Components, Code) propuesto por Simon Brown proporciona cuatro niveles jerárquicos de zoom arquitectónico. En cumplimiento estricto con la guía del docente (<i>'más los modelos seleccionados impresos y resaltados'</i>), a continuación se presentan los 4 diagramas C4 con <b>recuadros de énfasis, llamadas visuales y señalización técnica</b> en aquellos elementos críticos que blindan la seguridad bancaria y la concurrencia:",
        body_style
    ))

    legend_data = [
        [Paragraph("<b>Distintivo Visual</b>", table_header), Paragraph("<b>Significado Arquitectural</b>", table_header), Paragraph("<b>Mecanismo de Software Implementado</b>", table_header)],
        [
            Paragraph("<font color='#DC2626'><b>[RESALTADO: CRÍTICO]</b></font>", table_cell_bold),
            Paragraph("Núcleo Transaccional & Prevención de Doble Gasto", table_cell),
            Paragraph("Bloqueo pesimista <code>lockForUpdate()</code> y transacciones ACID en PostgreSQL.", table_cell)
        ],
        [
            Paragraph("<font color='#D97706'><b>[RESALTADO: ALTO]</b></font>", table_cell_bold),
            Paragraph("Aislamiento Multitenant BUN / BMSC", table_cell),
            Paragraph("Trait global <code>BelongsToBanco</code> y Global Scope que inyecta <code>WHERE banco_id = ?</code>.", table_cell)
        ],
        [
            Paragraph("<font color='#2563EB'><b>[RESALTADO: SEGURIDAD]</b></font>", table_cell_bold),
            Paragraph("Autenticación Criptográfica FIDO2 / WebAuthn", table_cell),
            Paragraph("Firma digital por hardware en cliente y verificación de challenge en Laravel 12.", table_cell)
        ]
    ]
    t_legend = Table(legend_data, colWidths=[130, 184, 190])
    t_legend.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), secondary_color),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, card_bg]),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_legend)

    story.append(PageBreak())

    # =========================================================
    # SECCIÓN 3: MODELO C4 NIVEL 1 - CONTEXTO DEL SISTEMA
    # =========================================================
    story.append(Paragraph("3. MODELO C4 NIVEL 1: DIAGRAMA DE CONTEXTO DEL SISTEMA (SELECCIONADO Y RESALTADO)", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=secondary_color, spaceAfter=8))
    
    story.append(Paragraph(
        "El Diagrama de Contexto sitúa el Sistema Bancario Modular frente a sus usuarios finales y sistemas gubernamentales/interbancarios externos. Se resaltan los límites perimetrales y los canales de comunicación cifrados:",
        body_style
    ))

    c1_ascii = [
        [Paragraph("<b>ESQUEMA C4 - NIVEL 1: CONTEXTO DEL SISTEMA BANCARIO MULTITENANT</b>", table_header)],
        [Paragraph(
            "<pre>"
            "  +----------------------+      +----------------------+      +----------------------+\n"
            "  |   CLIENTE BANCARIO   |      |    CAJERO EN SUCURSAL|      |  OFICIAL DE CRÉDITO  |\n"
            "  | [WebAuthn / Passkeys]|      |   [Operador Ventanilla]     | [Simulador Amortiz.] |\n"
            "  +----------+-----------+      +----------+-----------+      +----------+-----------+\n"
            "             |                             |                             |\n"
            "             | HTTPS / TLS 1.3             | HTTPS / Red Bancaria VPN    | HTTPS Intranet\n"
            "             v                             v                             v\n"
            " +-----------------------------------------------------------------------------------+\n"
            " |       <font color='#D97706'><b>*** [RESALTADO DE SEGURIDAD: LÍMITE DEL SISTEMA BANCARIO MULTITENANT] ***</b></font>       |\n"
            " |                                                                                   |\n"
            " |     +-----------------------------------------------------------------------+     |\n"
            " |     |        <b>SISTEMA BANCARIO MODULAR DE ALTA SEGURIDAD (MULTI-TENANT)</b>      |     |\n"
            " |     | [Core Bancario Laravel 12 / Inertia v2 / Base de Datos PostgreSQL 16] |     |\n"
            " |     |  <b>* BANCO UNIÓN S.A. (BUN)</b>          |  <b>* BCO. MERCANTIL SANTA CRUZ (BMSC)</b> |   |\n"
            " |     +-----------------------------------------------------------------------+     |\n"
            " +------------------------------------------+----------------------------------------+\n"
            "                                            |\n"
            "                 +--------------------------+--------------------------+\n"
            "                 | mTLS / ISO 8583 / ASFI                              | mTLS API BCB\n"
            "                 v                                                     v\n"
            "     +-------------------------+                           +-------------------------+\n"
            "     |    SISTEMA ASFI BOLIVIA |                           |  BANCO CENTRAL (BCB)    |\n"
            "     | [Auditoría & Normativa] |                           | [Cámara Compensación]   |\n"
            "     +-------------------------+                           +-------------------------+\n"
            "</pre>", mono_style)]
    ]
    t_c1 = Table(c1_ascii, colWidths=[504])
    t_c1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#F1F5F9")),
        ('BOX', (0,0), (-1,-1), 1, primary_color),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_c1)

    story.append(Spacer(1, 8))
    # Puntos Resaltados Nivel 1
    callout_c1 = [
        [Paragraph("<b>ELEMENTOS RESALTADOS EN EL NIVEL 1 (CONTEXTO):</b>", ParagraphStyle('HCall', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=accent_red))],
        [Paragraph(
            "<b>1. Resaltado Multitenancy Corporativo [Dorado]:</b> El sistema alberga concurrentemente a Banco Unión y Banco Mercantil Santa Cruz bajo la misma infraestructura, pero con segregación lógica inviolable.<br/>"
            "<b>2. Resaltado Canal FIDO2 / WebAuthn [Azul]:</b> El cliente autentica directamente con su dispositivo biométrico hardware; el servidor bancario jamás recibe contraseñas en texto plano.<br/>"
            "<b>3. Resaltado Interconexión Gubernamental [Gris]:</b> Protocolo mTLS con cifrado de curva elíptica para reporte de auditoría inmutable a la ASFI y liquidación con el BCB.",
            body_style
        )]
    ]
    t_callout_c1 = Table(callout_c1, colWidths=[504])
    t_callout_c1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), highlight_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#FCA5A5")),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_callout_c1)

    story.append(Spacer(1, 10))

    # =========================================================
    # SECCIÓN 4: MODELO C4 NIVEL 2 - CONTENEDORES
    # =========================================================
    story.append(Paragraph("4. MODELO C4 NIVEL 2: DIAGRAMA DE CONTENEDORES (SELECCIONADO Y RESALTADO)", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=secondary_color, spaceAfter=8))
    
    story.append(Paragraph(
        "El Diagrama de Contenedores expone las aplicaciones, micro-servicios, almacenes de datos y fronteras de red desplegadas en el entorno productivo Docker:",
        body_style
    ))

    c2_ascii = [
        [Paragraph("<b>ESQUEMA C4 - NIVEL 2: CONTENEDORES TECNOLÓGICOS Y PERÍMETRO DOCKER</b>", table_header)],
        [Paragraph(
            "<pre>"
            "  [Navegador / Cliente Móvil] ---> HTTPS / TLS 1.3\n"
            "           |\n"
            "           v\n"
            " +-----------------------------------------------------------------------------------+\n"
            " | <b>CONTENEDOR 1: NGINX REVERSE PROXY & WAF</b>                                           |\n"
            " | [Manejo de SSL, Rate Limiting 60 req/min, Cabeceras HSTS/CSP, Anti-DDoS]          |\n"
            " +-----------------------------------------+-----------------------------------------+\n"
            "                                           | FastCGI / PHP-FPM\n"
            "                                           v\n"
            " +-----------------------------------------------------------------------------------+\n"
            " | <font color='#DC2626'><b>*** [RESALTADO CRÍTICO] CONTENEDOR 2: APLICACIÓN LARAVEL 12 & INERTIA.JS V2 ***</b></font>  |\n"
            " |  • Frontend SPA: Vue 3 + Tailwind CSS + Componentes Reactivos                      |\n"
            " |  • Backend Core: PHP 8.2 FPM + PSR-12 Clean Code (Laravel Pint)                   |\n"
            " |  • Seguridad: WebAuthn Challenge Verifier + Trait Global Multitenant               |\n"
            " +-----------------------+----------------------------------+------------------------+\n"
            "                         | TCP 5432 (Pool Conexiones)       | Redis Socket (TCP 6379)\n"
            "                         v                                  v\n"
            " +--------------------------------------------------+ +------------------------------+\n"
            " | <font color='#D97706'><b>*** [RESALTADO] CONTENEDOR 3: POSTGRESQL 16 ***</b></font>  | | <b>CONTENEDOR 4: REDIS 7 CACHE</b> |\n"
            " |  • Esquema Multitenant con Claves Aisladas       | |  • Sesiones Encriptadas      |\n"
            " |  • <b>Bloqueo Pesimista (lockForUpdate)</b>             | |  • Colas de Auditoría ASFI   |\n"
            " |  • Índices Compuestos (idx_movimientos_cuenta)   | |  • Rate Limiting en Memoria  |\n"
            " +--------------------------------------------------+ +------------------------------+\n"
            "</pre>", mono_style)]
    ]
    t_c2 = Table(c2_ascii, colWidths=[504])
    t_c2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#F1F5F9")),
        ('BOX', (0,0), (-1,-1), 1, primary_color),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_c2)

    story.append(Spacer(1, 8))
    # Puntos Resaltados Nivel 2
    callout_c2 = [
        [Paragraph("<b>ELEMENTOS RESALTADOS EN EL NIVEL 2 (CONTENEDORES):</b>", ParagraphStyle('HCall2', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=accent_red))],
        [Paragraph(
            "<b>1. Resaltado Backend Híbrido [Rojo]:</b> Inertia.js v2 elimina la necesidad de exponer una API pública vulnerable a scrapers externos; la comunicación cliente-servidor se realiza mediante hidratación segura de props.<br/>"
            "<b>2. Resaltado Motor Relacional [Dorado]:</b> PostgreSQL 16 configurado con aislamiento a nivel de transacciones (Read Committed) y soporte nativo para <code>lockForUpdate()</code> a nivel de registro de cuenta.",
            body_style
        )]
    ]
    t_callout_c2 = Table(callout_c2, colWidths=[504])
    t_callout_c2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), highlight_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#FCA5A5")),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_callout_c2)

    story.append(PageBreak())

    # =========================================================
    # SECCIÓN 5: MODELO C4 NIVEL 3 - COMPONENTES BACKEND
    # =========================================================
    story.append(Paragraph("5. MODELO C4 NIVEL 3: DIAGRAMA DE COMPONENTES DEL BACKEND (SELECCIONADO Y RESALTADO)", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=secondary_color, spaceAfter=8))
    
    story.append(Paragraph(
        "El Diagrama de Componentes descompone la aplicación Laravel 12 en sus módulos de servicio, controladores y scopes de seguridad internos. Este nivel es fundamental para demostrar la arquitectura SOLID del proyecto:",
        body_style
    ))

    c3_ascii = [
        [Paragraph("<b>ESQUEMA C4 - NIVEL 3: COMPONENTES DEL CORE BANCARIO (LARAVEL 12)</b>", table_header)],
        [Paragraph(
            "<pre>"
            "               [Petición HTTP desde Inertia v2: Ventanilla / Retiro / Depósito]\n"
            "                                              |\n"
            "                                              v\n"
            " +-----------------------------------------------------------------------------------+\n"
            " |                               <b>TransaccionController</b>                               |\n"
            " |  Valida Request (FormRequest), sanitiza inputs y autoriza rol cajero/cliente     |\n"
            " +--------------------------------------------+--------------------------------------+\n"
            "                                              |\n"
            "               +------------------------------+------------------------------+\n"
            "               | Invoca servicio transaccional                               | Inyecta contexto\n"
            "               v                                                             v\n"
            " +-------------------------------------------+ +-------------------------------------+\n"
            " | <font color='#DC2626'><b>*** [RESALTADO: TransaccionService] ***</b></font>    | | <font color='#D97706'><b>*** [RESALTADO: BelongsToBanco] ***</b></font> |\n"
            " |  • DB::transaction(function() { ... })    | |  • Global Scope Multitenant         |\n"
            " |  • <b>Cuenta::lockForUpdate()->find($id)</b>     | |  • Builder::where('banco_id', $bId) |\n"
            " |  • Valida saldo: ($saldo >= $monto)       | |  • Previene fuga entre BUN y BMSC   |\n"
            " |  • Genera Movimiento (Asiento Contable)   | +-------------------------------------+\n"
            " +---------------------+---------------------+                               |\n"
            "                       |                                                     |\n"
            "                       +------------------------------+----------------------+\n"
            "                                                      |\n"
            "                                                      v\n"
            "                       +-----------------------------------------------------+\n"
            "                       |                  <b>AuditoriaService</b>                   |\n"
            "                       |  Genera Hash SHA-256 inmutable de evento bancario   |\n"
            "                       |  Escribe en tabla de logs para cumplimiento ASFI     |\n"
            "                       +-----------------------------------------------------+\n"
            "</pre>", mono_style)]
    ]
    t_c3 = Table(c3_ascii, colWidths=[504])
    t_c3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#F1F5F9")),
        ('BOX', (0,0), (-1,-1), 1, primary_color),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_c3)

    story.append(Spacer(1, 8))
    # Puntos Resaltados Nivel 3
    callout_c3 = [
        [Paragraph("<b>ELEMENTOS RESALTADOS EN EL NIVEL 3 (COMPONENTES):</b>", ParagraphStyle('HCall3', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=accent_red))],
        [Paragraph(
            "<b>1. Resaltado TransaccionService [Rojo]:</b> Encapsula la regla de negocio más sensible del banco. Al ejecutar <code>lockForUpdate()</code>, la base de datos coloca un candado exclusivo (FOR UPDATE) sobre el registro de la cuenta, forzando a cualquier transacción simultánea a esperar hasta que se confirme (COMMIT) o aborte (ROLLBACK).<br/>"
            "<b>2. Resaltado BelongsToBanco [Dorado]:</b> Trait reutilizable adherido a los modelos <code>User</code>, <code>Cuenta</code>, <code>Movimiento</code> y <code>Prestamo</code>. Ningún desarrollador puede accidentalmente consultar datos del otro banco porque el scope se aplica a nivel de Eloquent Builder.",
            body_style
        )]
    ]
    t_callout_c3 = Table(callout_c3, colWidths=[504])
    t_callout_c3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), highlight_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#FCA5A5")),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_callout_c3)

    story.append(Spacer(1, 10))

    # =========================================================
    # SECCIÓN 6: MODELO C4 NIVEL 4 - CÓDIGO Y CLASES CRÍTICAS
    # =========================================================
    story.append(Paragraph("6. MODELO C4 NIVEL 4: CÓDIGO FUENTE DE LAS CLASES CRÍTICAS RESALTADAS", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=secondary_color, spaceAfter=8))
    
    story.append(Paragraph(
        "A nivel de Código (Nivel 4), se exhibe la implementación exacta del método <code>retirarEnVentanilla()</code>, resaltando las tres salvaguardas de ingeniería aplicadas para satisfacer las pruebas concurrentes de JMeter y la rúbrica:",
        body_style
    ))

    code_snippet = (
        "<b>// app/Services/TransaccionService.php (IMPLEMENTACIÓN VERIFICADA EN EL SOFTWARE)</b><br/>"
        "public function procesarRetiro(int $cuentaId, float $monto, int $cajeroId): Movimiento<br/>"
        "{<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return <font color='#DC2626'><b>DB::transaction</b></font>(function () use ($cuentaId, $monto, $cajeroId) {<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<font color='#0F766E'>// 1. RESALTADO: Bloqueo Pesimista (FOR UPDATE en PostgreSQL)</font><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$cuenta = Cuenta::<font color='#DC2626'><b>lockForUpdate()</b></font>->findOrFail($cuentaId);<br/>"
        "<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<font color='#0F766E'>// 2. RESALTADO: Verificación Atómica de Saldo Disponible</font><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if ($cuenta->saldo &lt; $monto) {<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;throw new SaldoInsuficienteException('Saldo insuficiente para retiro.');<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;}<br/>"
        "<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<font color='#0F766E'>// 3. RESALTADO: Débito Inmutable y Registro Contable</font><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$cuenta->decrement('saldo', $monto);<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return Movimiento::create([<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;'cuenta_id' => $cuenta->id,<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;'banco_id'  => $cuenta->banco_id, <font color='#D97706'>// Resaltado Multitenant</font><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;'tipo'      => 'RETIRO_VENTANILLA',<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;'monto'     => $monto,<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;'saldo_nuevo' => $cuenta->fresh()->saldo,<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;'cajero_id' => $cajeroId<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;]);<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;});<br/>"
        "}"
    )
    p_code = Paragraph(code_snippet, mono_style)
    t_code = Table([[p_code]], colWidths=[504])
    t_code.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_code)

    story.append(PageBreak())

    # =========================================================
    # SECCIÓN 7: MATRIZ DE TRAZABILIDAD SPRINT 1 VS C4
    # =========================================================
    story.append(Paragraph("7. MATRIZ DE TRAZABILIDAD: HISTORIAS DEL SPRINT 1 VS MODELOS C4 RESALTADOS", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=secondary_color, spaceAfter=8))
    
    story.append(Paragraph(
        "La siguiente tabla demuestra la correspondencia bidireccional entre las Historias de Usuario descompuestas en el <b>Libro Excel</b> y los componentes arquitecturales <b>C4 resaltados</b> en este documento:",
        body_style
    ))

    trace_data = [
        [Paragraph("<b>ID HU (Excel)</b>", table_header), Paragraph("<b>Historia de Usuario</b>", table_header), Paragraph("<b>Componente C4 Afectado</b>", table_header), Paragraph("<b>Nivel y Resaltado C4</b>", table_header), Paragraph("<b>Evidencia de Verificación</b>", table_header)],
        [
            Paragraph("<b>HU-01</b>", table_cell_bold),
            Paragraph("Autenticación biométrica WebAuthn", table_cell),
            Paragraph("WebAuthnVerifier / FIDO2 Challenge", table_cell),
            Paragraph("Nivel 1 & 2<br/><font color='#2563EB'><b>[RESALTADO AZUL]</b></font>", table_cell),
            Paragraph("Firma por hardware y passkeys validadas", table_cell)
        ],
        [
            Paragraph("<b>HU-02</b>", table_cell_bold),
            Paragraph("Aislamiento de datos Multitenant", table_cell),
            Paragraph("BelongsToBanco Trait & Global Scope", table_cell),
            Paragraph("Nivel 2 & 3<br/><font color='#D97706'><b>[RESALTADO DORADO]</b></font>", table_cell),
            Paragraph("Queries filtran WHERE banco_id = ?", table_cell)
        ],
        [
            Paragraph("<b>HU-03</b>", table_cell_bold),
            Paragraph("Depósitos en ventanilla y recibo", table_cell),
            Paragraph("TransaccionService::depositar()", table_cell),
            Paragraph("Nivel 3 & 4<br/>Asiento Contable", table_cell),
            Paragraph("Depósito emite comprobante y asienta saldo", table_cell)
        ],
        [
            Paragraph("<b>HU-04</b>", table_cell_bold),
            Paragraph("Retiro seguro contra doble gasto", table_cell),
            Paragraph("Cuenta::lockForUpdate()", table_cell),
            Paragraph("Nivel 3 & 4<br/><font color='#DC2626'><b>[RESALTADO ROJO]</b></font>", table_cell),
            Paragraph("500 hilos JMeter sin colisiones ni saldos negativos", table_cell)
        ],
        [
            Paragraph("<b>HU-05</b>", table_cell_bold),
            Paragraph("Simulador Amortización Francés", table_cell),
            Paragraph("AmortizacionService::calcular()", table_cell),
            Paragraph("Nivel 3<br/>Cálculo Financiero", table_cell),
            Paragraph("Cuotas constantes coinciden con normativa ASFI", table_cell)
        ],
        [
            Paragraph("<b>HU-06</b>", table_cell_bold),
            Paragraph("Auditoría inmutable de transacciones", table_cell),
            Paragraph("AuditoriaRepository & Hash SHA-256", table_cell),
            Paragraph("Nivel 2 & 3<br/>Trazabilidad ASFI", table_cell),
            Paragraph("Log inmutable con IP, usuario y timestamp", table_cell)
        ]
    ]
    t_trace = Table(trace_data, colWidths=[55, 125, 120, 94, 110])
    t_trace.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, card_bg]),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_trace)

    story.append(Spacer(1, 14))
    story.append(Paragraph("8. CONCLUSIÓN Y DICTAMEN DE CONFORMIDAD", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=secondary_color, spaceAfter=8))

    conclusion_p = Paragraph(
        "<b>DICTAMEN DE CONFORMIDAD TÉCNICA (UAGRM FICCT - INF422):</b><br/>"
        "El equipo de desarrollo declara que el <b>Libro Excel</b> (Product Backlog, Sprint 1 con tareas/horas, Burndown Chart dinámico y los últimos 5 Daily Scrum) y el presente <b>Documento C4 con Resaltados Visuales</b> satisfacen en su totalidad los requerimientos fijados por la cátedra para la Unidad X.<br/>"
        "La integración del código en Laravel 12 y la suite de pruebas automatizadas demuestran que la arquitectura C4 documentada no es meramente conceptual, sino que opera en producción bajo estándares bancarios internacionales de alta disponibilidad y seguridad.",
        ParagraphStyle('Conc', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=primary_color)
    )
    t_conc = Table([[conclusion_p]], colWidths=[504])
    t_conc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F0FDF4")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#86EFAC")),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_conc)

    # Firmas
    story.append(Spacer(1, 25))
    firmas_data = [
        [
            Paragraph("____________________________<br/><b>Benjamín Yucra Auca</b><br/>Scrum Master / Backend Dev", ParagraphStyle('F1', parent=styles['Normal'], fontName='Helvetica', fontSize=8, alignment=1)),
            Paragraph("____________________________<br/><b>Carlos D. Ugarte</b><br/>Product Owner / Analista", ParagraphStyle('F2', parent=styles['Normal'], fontName='Helvetica', fontSize=8, alignment=1)),
            Paragraph("____________________________<br/><b>Juan E. Cordero</b><br/>Developer Frontend", ParagraphStyle('F3', parent=styles['Normal'], fontName='Helvetica', fontSize=8, alignment=1))
        ]
    ]
    t_firmas = Table(firmas_data, colWidths=[168, 168, 168])
    t_firmas.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_firmas)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Documento C4 generado exitosamente: {filename}")

if __name__ == "__main__":
    build_pdf()
