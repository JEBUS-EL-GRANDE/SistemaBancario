# -*- coding: utf-8 -*-
"""
Generador de Documento Académico PDF:
UNIDAD VIII: ESTIMACIÓN Y GESTIÓN
1. Cronograma de Tareas Planificadas en Jira (Scrum, Épicas, Sprints 1, 2 y 3, Gantt)
2. Estimación del Proyecto mediante Puntos de Función (FPA - Albrecht / IFPUG 4.3)
   - Componentes No Ajustados (EI, EO, EQ, ILF, EIF)
   - Factores de Ajuste Técnico (14 GSC de Albrecht, TDI y VAF)
   - Cálculo de Puntos de Función Ajustados (AFP)
3. Estimación de Esfuerzo (Horas-Hombre), Productividad, Cronograma y Costo
4. Estimación Ágil por Story Points (Fibonacci) y Velocidad del Equipo
5. Matriz de Trazabilidad Integral de Gestión

Materia: Ingeniería de Software I (INF422)
Docente: Ing. Rolando Lijerón Lijerón
Carrera: Ingeniería en Sistemas / Ingeniería Informática — UAGRM FICCT
Equipo Scrum: Benjamín Yucra, Carlos D. Ugarte, Juan E. Cordero
"""

import os
import sys
import shutil
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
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
        if self._pageNumber == 1:
            return  # Portada

        self.saveState()
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#475569"))

        # Encabezado
        self.drawString(54, 752, "UAGRM FICCT • INGENIERÍA DE SOFTWARE I (INF422)")
        self.setFont("Helvetica", 8)
        self.drawRightString(558, 752, "UNIDAD VIII: ESTIMACIÓN Y GESTIÓN (JIRA & PUNTOS DE FUNCIÓN)")
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.6)
        self.line(54, 744, 558, 744)

        # Pie de página
        self.line(54, 45, 558, 45)
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748b"))
        self.drawString(54, 32, "Docente: Ing. Rolando Lijerón Lijerón | Sistema Bancario Modular Multi-Tenant")
        page_text = f"Página {self._pageNumber} de {page_count}"
        self.drawRightString(558, 32, page_text)
        self.restoreState()

def build_pdf(filename="Documento_Estimacion_y_Gestion_Jira_Puntos_Funcion_Sistema_Bancario.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    c_primary = colors.HexColor("#0f172a")     # Slate 900
    c_blue = colors.HexColor("#1e3a8a")        # Blue 900
    c_sky = colors.HexColor("#0284c7")         # Sky 600
    c_emerald = colors.HexColor("#047857")     # Emerald 700
    c_dark = colors.HexColor("#1e293b")        # Slate 800
    c_muted = colors.HexColor("#475569")       # Slate 600
    c_border = colors.HexColor("#cbd5e1")      # Slate 300
    c_indigo = colors.HexColor("#4338ca")      # Indigo 700

    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=25,
        textColor=c_blue,
        alignment=0,
    )

    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10.5,
        leading=14.5,
        textColor=c_muted,
        alignment=0,
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=c_blue,
        spaceBefore=10,
        spaceAfter=5,
        keepWithNext=True,
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13,
        textColor=c_dark,
        spaceBefore=7,
        spaceAfter=3.5,
        keepWithNext=True,
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12.5,
        textColor=colors.HexColor("#334155"),
        spaceAfter=5,
    )

    meta_style = ParagraphStyle(
        'Meta_Style',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#475569"),
    )

    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=11,
        textColor=colors.white,
        alignment=1,
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.8,
        leading=10.5,
        textColor=colors.HexColor("#1e293b"),
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=table_cell,
        fontName='Helvetica-Bold',
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.2,
        leading=9.5,
        textColor=colors.HexColor("#0f172a"),
    )

    story = []

    # =========================================================================
    # PORTADA ACADÉMICA OFICIAL (FICHA DE EVALUACIÓN UAGRM FICCT)
    # =========================================================================
    story.append(Paragraph("UNIVERSIDAD AUTÓNOMA GABRIEL RENÉ MORENO", ParagraphStyle(
        'UagrmHeader', fontName='Helvetica-Bold', fontSize=13, leading=16, textColor=c_blue
    )))
    story.append(Paragraph("FACULTAD DE INGENIERÍA EN CIENCIAS DE LA COMPUTACIÓN Y TELECOMUNICACIONES (FICCT)", ParagraphStyle(
        'FicctHeader', fontName='Helvetica-Bold', fontSize=9.5, leading=13, textColor=c_muted
    )))
    story.append(Paragraph("Carrera de Ingeniería en Sistemas / Ingeniería Informática", ParagraphStyle(
        'CarreraHeader', fontName='Helvetica', fontSize=9, leading=12, textColor=c_muted
    )))
    story.append(Spacer(1, 10))

    banner_data = [[
        Paragraph("<font color='white'><b>GUÍA RESUMEN POR UNIDAD — PROYECTO FINAL DE SOFTWARE (INF422)</b></font>", ParagraphStyle(
            'BannerText', fontName='Helvetica-Bold', fontSize=9.5, leading=13, alignment=1
        ))
    ]]
    banner_table = Table(banner_data, colWidths=[504])
    banner_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), c_blue),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(banner_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("UNIDAD VIII: ESTIMACIÓN Y GESTIÓN", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Cronograma de Tareas en Jira (Sprints 1, 2 y 3) y Memoria de Cálculo de Estimación de Esfuerzo por Puntos de Función (FPA / Albrecht)", subtitle_style))
    story.append(Spacer(1, 10))

    # Ficha Técnica de la Guía Oficial (Formato idéntico al silabario)
    ficha_data = [
        [Paragraph("<b>Nombre del Proyecto / Sistema:</b>", meta_style), Paragraph("<b>Sistema Bancario Modular de Alta Seguridad (Multi-Tenant)</b>", meta_style)],
        [Paragraph("<b>Materia y Sigla:</b>", meta_style), Paragraph("Ingeniería de Software I (INF422) • Grupo Oficial", meta_style)],
        [Paragraph("<b>Docente Titular:</b>", meta_style), Paragraph("<b>Ing. Rolando Lijerón Lijerón</b>", meta_style)],
        [Paragraph("<b>Integrantes del Equipo (Scrum Team):</b>", meta_style), Paragraph("<b>Benjamín Yucra</b> (Scrum Master + Backend)<br/><b>Carlos D. Ugarte</b> (Product Owner + Analista)<br/><b>Juan E. Cordero</b> (Developer – Frontend)", meta_style)],
        [Paragraph("<b>Enlace Repositorio GitHub:</b>", meta_style), Paragraph("<font color='#0284c7'><u>https://github.com/JEBUS-EL-GRANDE/SistemaBancario.git</u></font>", meta_style)],
        [Paragraph("<b>Herramienta de Gestión Ágil:</b>", meta_style), Paragraph("Jira Software Cloud (Backlog, Épicas, Sprints, Tablero Kanban)", meta_style)],
        [Paragraph("<b>Método de Estimación Formal:</b>", meta_style), Paragraph("Análisis de Puntos de Función (IFPUG / Allan Albrecht) + Story Points (Fibonacci)", meta_style)],
    ]
    ficha_table = Table(ficha_data, colWidths=[150, 354])
    ficha_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(ficha_table)
    story.append(Spacer(1, 10))

    # Cuadro de verificación del silabario (La fila exacta de la imagen del docente)
    silabario_data = [
        [
            Paragraph("<b>Check</b>", table_header),
            Paragraph("<b>Unidad / Tema del Silabario</b>", table_header),
            Paragraph("<b>Entregable Aplicado al Proyecto Final (Resumen)</b>", table_header),
        ],
        [
            Paragraph("<b>[ X ]</b>", ParagraphStyle('Check', alignment=1, fontName='Helvetica-Bold', fontSize=10, textColor=c_emerald)),
            Paragraph("<b>VIII. Estimación y Gestión</b>", table_cell_bold),
            Paragraph(
                "• <b>Cronograma de tareas planificadas en Jira:</b> Épicas, desglose de los 3 Sprints de desarrollo (Semanas 1 a 6) con tareas técnicas, responsables (Carlos Ugarte, Benjamín Yucra, Juan Cordero), estimaciones en horas y avance.<br/>"
                "• <b>Estimación del proyecto (Puntos de Función / Esfuerzo):</b> Cálculo riguroso según el método de Allan Albrecht (IFPUG 4.3): 1) Conteo de componentes transaccionales y de datos (EI, EO, EQ, ILF, EIF); 2) Evaluación de los 14 factores de ajuste técnico (VAF = 1.29); 3) Obtención de Puntos de Función Ajustados (AFP = 428.28 PF); 4) Conversión a esfuerzo (Horas-Hombre, Duración y Costo) complementado con Story Points (59 SP).",
                table_cell
            ),
        ]
    ]
    silabario_table = Table(silabario_data, colWidths=[40, 140, 324])
    silabario_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor("#eff6ff")),
        ('ALIGN', (0, 1), (0, 1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(silabario_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 1: CRONOGRAMA DE TAREAS PLANIFICADAS EN JIRA
    # =========================================================================
    story.append(Paragraph("1. Cronograma y Gestión de Tareas en Jira Software (Scrum)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Para la gestión y seguimiento del ciclo de vida ágil se utilizó la herramienta <b>Jira Software Cloud</b>. "
        "El proyecto se desglosó en <b>6 Épicas (Epics)</b> que agrupan las 9 Historias de Usuario, planificadas y ejecutadas "
        "en <b>3 Sprints consecutivos de 2 semanas de duración</b> (6 semanas / 1.5 meses de desarrollo total):",
        body_style
    ))

    # Resumen de Sprints
    sprints_data = [
        [
            Paragraph("<b>Sprint en Jira</b>", table_header),
            Paragraph("<b>Objetivo del Sprint (Sprint Goal)</b>", table_header),
            Paragraph("<b>Historias de Usuario Asignadas</b>", table_header),
            Paragraph("<b>Duración y Fechas</b>", table_header),
            Paragraph("<b>Estado</b>", table_header),
        ],
        [
            Paragraph("<b>Sprint 1</b>", table_cell_bold),
            Paragraph("Establecer el núcleo de seguridad, roles RBAC, expediente KYC y cuentas.", table_cell),
            Paragraph("<b>HU-001:</b> Usuarios y Roles<br/><b>HU-002:</b> Clientes KYC<br/><b>HU-004:</b> Apertura de Cuentas", table_cell),
            Paragraph("Semanas 1 y 2<br/>(10 días hábiles)", table_cell),
            Paragraph("<font color='#047857'><b>COMPLETADO</b><br/>(100%)</font>", table_cell),
        ],
        [
            Paragraph("<b>Sprint 2</b>", table_cell_bold),
            Paragraph("Construir la ventanilla financiera con depósitos, retiros y biometría WebAuthn.", table_cell),
            Paragraph("<b>HU-003:</b> Biometría FIDO2<br/><b>HU-005:</b> Depósitos Ventanilla<br/><b>HU-006:</b> Retiros con Huella", table_cell),
            Paragraph("Semanas 3 y 4<br/>(10 días hábiles)", table_cell),
            Paragraph("<font color='#047857'><b>COMPLETADO</b><br/>(100%)</font>", table_cell),
        ],
        [
            Paragraph("<b>Sprint 3</b>", table_cell_bold),
            Paragraph("Habilitar banca web, transferencias, motor de amortización y bitácora forense.", table_cell),
            Paragraph("<b>HU-007:</b> Transferencias Web<br/><b>HU-008:</b> Simulador Préstamos<br/><b>HU-009:</b> Auditoría Forense", table_cell),
            Paragraph("Semanas 5 y 6<br/>(10 días hábiles)", table_cell),
            Paragraph("<font color='#047857'><b>COMPLETADO</b><br/>(100%)</font>", table_cell),
        ],
    ]
    sprints_table = Table(sprints_data, colWidths=[70, 160, 140, 75, 59])
    sprints_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('ALIGN', (4, 1), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(sprints_table)
    story.append(Spacer(1, 8))

    # Matriz Detallada de Tareas Técnicas en Jira
    story.append(Paragraph("Desglose de Tareas Técnicas por Integrante en Jira (Backlog & Work Items):", h2_style))

    jira_tasks = [
        [
            Paragraph("<b>Clave Jira</b>", table_header),
            Paragraph("<b>Tarea Técnica Planificada</b>", table_header),
            Paragraph("<b>HU Asociada</b>", table_header),
            Paragraph("<b>Responsable</b>", table_header),
            Paragraph("<b>Horas Est. / Reales</b>", table_header),
            Paragraph("<b>Estado Jira</b>", table_header),
        ],
        [
            Paragraph("<b>BAN-101</b>", code_style),
            Paragraph("Diseño de migraciones PostgreSQL para usuarios, roles y permisos RBAC.", table_cell),
            Paragraph("HU-001", table_cell),
            Paragraph("Carlos D. Ugarte", table_cell),
            Paragraph("12h / 10h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
        [
            Paragraph("<b>BAN-102</b>", code_style),
            Paragraph("Implementación del Trait Global Multi-Tenant <code>BelongsToBanco</code>.", table_cell),
            Paragraph("HU-001", table_cell),
            Paragraph("Benjamín Yucra", table_cell),
            Paragraph("16h / 14h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
        [
            Paragraph("<b>BAN-103</b>", code_style),
            Paragraph("Vistas de expediente KYC y validación de documentos de clientes en Vue 3.", table_cell),
            Paragraph("HU-002", table_cell),
            Paragraph("Juan E. Cordero", table_cell),
            Paragraph("14h / 12h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
        [
            Paragraph("<b>BAN-104</b>", code_style),
            Paragraph("Controlador de apertura de cuentas y generación de número único de 10 dígitos.", table_cell),
            Paragraph("HU-004", table_cell),
            Paragraph("Carlos D. Ugarte", table_cell),
            Paragraph("10h / 9h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
        [
            Paragraph("<b>BAN-201</b>", code_style),
            Paragraph("Lógica de Depósito con bloqueo pesimista <code>lockForUpdate</code> y transacción ACID.", table_cell),
            Paragraph("HU-005", table_cell),
            Paragraph("Benjamín Yucra", table_cell),
            Paragraph("18h / 16h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
        [
            Paragraph("<b>BAN-202</b>", code_style),
            Paragraph("Integración de WebAuthn FIDO2 en frontend (JavaScript Credentials API).", table_cell),
            Paragraph("HU-003", table_cell),
            Paragraph("Juan E. Cordero", table_cell),
            Paragraph("20h / 18h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
        [
            Paragraph("<b>BAN-203</b>", code_style),
            Paragraph("Controlador de Retiro con verificación de saldo diario y firma biométrica.", table_cell),
            Paragraph("HU-006", table_cell),
            Paragraph("Benjamín Yucra", table_cell),
            Paragraph("18h / 17h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
        [
            Paragraph("<b>BAN-301</b>", code_style),
            Paragraph("Motor de cálculo financiero de cuotas de amortización Francesa y Alemana.", table_cell),
            Paragraph("HU-008", table_cell),
            Paragraph("Benjamín Yucra", table_cell),
            Paragraph("16h / 15h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
        [
            Paragraph("<b>BAN-302</b>", code_style),
            Paragraph("Componente interactivo del Simulador de Préstamos y evaluación del 40% en Vue.", table_cell),
            Paragraph("HU-008", table_cell),
            Paragraph("Juan E. Cordero", table_cell),
            Paragraph("14h / 13h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
        [
            Paragraph("<b>BAN-303</b>", code_style),
            Paragraph("Auditoría forense inmutable con Observer en Laravel y tabla bitácora.", table_cell),
            Paragraph("HU-009", table_cell),
            Paragraph("Carlos D. Ugarte", table_cell),
            Paragraph("12h / 11h", table_cell),
            Paragraph("<font color='#047857'><b>DONE</b></font>", table_cell),
        ],
    ]
    jira_table = Table(jira_tasks, colWidths=[55, 185, 64, 85, 65, 50])
    jira_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('ALIGN', (0, 1), (0, -1), 'CENTER'),
        ('ALIGN', (4, 1), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(jira_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 2: ESTIMACIÓN DEL PROYECTO MEDIANTE PUNTOS DE FUNCIÓN (FPA)
    # =========================================================================
    story.append(Paragraph("2. Estimación Mediante Análisis de Puntos de Función (FPA - Albrecht)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El método de <b>Puntos de Función (Function Point Analysis - FPA)</b>, estandarizado por el <b>IFPUG (International "
        "Function Point Users Group)</b> y basado en los postulados de <b>Allan Albrecht</b>, mide el tamaño funcional del software "
        "de manera independiente a la tecnología de programación utilizada.",
        body_style
    ))

    # Paso 1: Puntos de Función No Ajustados (UFP)
    story.append(Paragraph("Paso 1: Conteo de Componentes Funcionales No Ajustados (UFP):", h2_style))

    ufp_data = [
        [
            Paragraph("<b>Tipo de Componente Funcional</b>", table_header),
            Paragraph("<b>Descripción en el Sistema Bancario</b>", table_header),
            Paragraph("<b>Baja (Peso)</b>", table_header),
            Paragraph("<b>Media (Peso)</b>", table_header),
            Paragraph("<b>Alta (Peso)</b>", table_header),
            Paragraph("<b>Total Puntos</b>", table_header),
        ],
        [
            Paragraph("<b>Entradas Externas (EI)</b>", table_cell_bold),
            Paragraph("Depósito, Retiro, Solicitud Préstamo, Apertura Cuenta, Registro KYC, Login, Transferencia.", table_cell),
            Paragraph("2 &times; 3 = 6", table_cell),
            Paragraph("4 &times; 4 = 16", table_cell),
            Paragraph("3 &times; 6 = 18", table_cell),
            Paragraph("<b>40 PF</b>", table_cell_bold),
        ],
        [
            Paragraph("<b>Salidas Externas (EO)</b>", table_cell_bold),
            Paragraph("Comprobante Depósito, Papeleta Retiro con Hash, Cronograma Francés/Alemán, Extracto, Reporte.", table_cell),
            Paragraph("1 &times; 4 = 4", table_cell),
            Paragraph("3 &times; 5 = 15", table_cell),
            Paragraph("2 &times; 7 = 14", table_cell),
            Paragraph("<b>33 PF</b>", table_cell_bold),
        ],
        [
            Paragraph("<b>Consultas Externas (EQ)</b>", table_cell_bold),
            Paragraph("Consulta Saldo, Búsqueda Titular por CI, Consulta Movimientos, Consulta Bitácora.", table_cell),
            Paragraph("2 &times; 3 = 6", table_cell),
            Paragraph("2 &times; 4 = 8", table_cell),
            Paragraph("1 &times; 6 = 6", table_cell),
            Paragraph("<b>20 PF</b>", table_cell_bold),
        ],
        [
            Paragraph("<b>Archivos Lógicos Internos (ILF)</b>", table_cell_bold),
            Paragraph("Tablas: <code>cuentas, clientes, transacciones, prestamos, cuotas, users, bitacora</code>.", table_cell),
            Paragraph("1 &times; 7 = 7", table_cell),
            Paragraph("4 &times; 10 = 40", table_cell),
            Paragraph("3 &times; 15 = 45", table_cell),
            Paragraph("<b>92 PF</b>", table_cell_bold),
        ],
        [
            Paragraph("<b>Archivos de Interfaz Externa (EIF)</b>", table_cell_bold),
            Paragraph("Servicio WebAuthn FIDO2, Pasarela SMS/Email, Interfaz Regulatoria ASFI.", table_cell),
            Paragraph("1 &times; 5 = 5", table_cell),
            Paragraph("2 &times; 7 = 14", table_cell),
            Paragraph("1 &times; 10 = 10", table_cell),
            Paragraph("<b>29 PF</b>", table_cell_bold),
        ],
        [
            Paragraph("<b>TOTAL PUNTOS NO AJUSTADOS (UFP)</b>", table_cell_bold),
            Paragraph("<b>Suma consolidada de los 5 tipos de componentes</b>", table_cell),
            Paragraph("—", table_cell),
            Paragraph("—", table_cell),
            Paragraph("—", table_cell),
            Paragraph("<font color='#047857'><b>214 UFP</b></font>", table_cell_bold),
        ],
    ]
    ufp_table = Table(ufp_data, colWidths=[120, 164, 55, 55, 55, 55])
    ufp_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -2), [colors.white, colors.HexColor("#f8fafc")]),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor("#eff6ff")),
        ('ALIGN', (2, 1), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(ufp_table)
    story.append(Spacer(1, 8))

    # Paso 2: Factores de Ajuste Técnico (14 GSC)
    story.append(Paragraph("Paso 2: Evaluación de las 14 Características Generales del Sistema (GSC):", h2_style))

    gsc_data = [
        [
            Paragraph("<b>Característica General (GSC de Albrecht)</b>", table_header),
            Paragraph("<b>Puntaje (0 a 5)</b>", table_header),
            Paragraph("<b>Justificación de Ingeniería en el Sistema Bancario</b>", table_header),
        ],
        [Paragraph("1. Comunicación de datos", table_cell_bold), Paragraph("5", table_cell), Paragraph("Múltiples terminales comunicadas por protocolos HTTPS y WebSockets.", table_cell)],
        [Paragraph("2. Procesamiento distribuido", table_cell_bold), Paragraph("4", table_cell), Paragraph("Separación multicapa: Servidor Web Nginx, Backend PHP y DB PostgreSQL.", table_cell)],
        [Paragraph("3. Rendimiento crítico", table_cell_bold), Paragraph("5", table_cell), Paragraph("Exigencia estricta de respuesta en ventanilla &lt; 1,000 ms.", table_cell)],
        [Paragraph("4. Configuración altamente utilizada", table_cell_bold), Paragraph("4", table_cell), Paragraph("Carga intensiva concurrente en horarios de atención al público.", table_cell)],
        [Paragraph("5. Frecuencia de transacciones", table_cell_bold), Paragraph("5", table_cell), Paragraph("Alto volumen diario de depósitos, retiros y transferencias.", table_cell)],
        [Paragraph("6. Entrada de datos en línea", table_cell_bold), Paragraph("5", table_cell), Paragraph("Captura interactiva de montos, clientes y huellas dactilares.", table_cell)],
        [Paragraph("7. Eficiencia para el usuario final", table_cell_bold), Paragraph("5", table_cell), Paragraph("Atajos rápidos para minimizar la digitación a solo 2 clics por retiro.", table_cell)],
        [Paragraph("8. Actualización en línea", table_cell_bold), Paragraph("5", table_cell), Paragraph("Impacto inmediato en saldos mediante transacciones atómicas ACID.", table_cell)],
        [Paragraph("9. Complejidad del procesamiento lógico", table_cell_bold), Paragraph("5", table_cell), Paragraph("Fórmulas financieras de amortización y evaluación del 40% de endeudamiento.", table_cell)],
        [Paragraph("10. Reusabilidad del código", table_cell_bold), Paragraph("4", table_cell), Paragraph("Componentes modulares en Vue 3 y Servicios desacoplados en Laravel.", table_cell)],
        [Paragraph("11. Facilidad de instalación", table_cell_bold), Paragraph("4", table_cell), Paragraph("Despliegue automatizado con contenedores Docker y Docker Compose.", table_cell)],
        [Paragraph("12. Facilidad operacional", table_cell_bold), Paragraph("4", table_cell), Paragraph("Respaldos de base de datos automatizados y bitácora forense de auditoría.", table_cell)],
        [Paragraph("13. Múltiples sitios / Multi-tenancy", table_cell_bold), Paragraph("5", table_cell), Paragraph("Aislamiento estricto de dos bancos (Banco Unión y BMSC) en una sola instancia.", table_cell)],
        [Paragraph("14. Facilidad de cambio", table_cell_bold), Paragraph("4", table_cell), Paragraph("Arquitectura SOLID preparada para añadir nuevos canales como Banca Móvil.", table_cell)],
        [
            Paragraph("<b>GRADO TOTAL DE INFLUENCIA (TDI)</b>", table_cell_bold),
            Paragraph("<b>64 / 70</b>", table_cell_bold),
            Paragraph("<b>Nivel de influencia técnica de alta exigencia (Sistema Financiero Crítico)</b>", table_cell),
        ],
    ]
    gsc_table = Table(gsc_data, colWidths=[150, 60, 294])
    gsc_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -2), [colors.white, colors.HexColor("#f8fafc")]),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor("#eff6ff")),
        ('ALIGN', (1, 1), (1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 2.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.2),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(gsc_table)

    story.append(PageBreak())

    # Paso 3: Cálculo Final de AFP y Memoria Matemática
    story.append(Paragraph("Paso 3: Cálculo de Puntos de Función Ajustados (AFP) y Memoria Matemática", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Aplicando la fórmula matemática formal de Albrecht para el <b>Factor de Ajuste de Valor (VAF)</b> y los <b>Puntos de Función Ajustados (AFP)</b>:",
        body_style
    ))

    formula_data = [
        [Paragraph("<b>Fórmula de Albrecht</b>", table_header), Paragraph("<b>Sustitución con Valores del Proyecto</b>", table_header), Paragraph("<b>Resultado Obtenido</b>", table_header)],
        [
            Paragraph("<b>VAF = 0.65 + (0.01 &times; TDI)</b>", table_cell_bold),
            Paragraph("VAF = 0.65 + (0.01 &times; 64) = 0.65 + 0.64", table_cell),
            Paragraph("<font color='#047857'><b>VAF = 1.29</b></font>", table_cell_bold),
        ],
        [
            Paragraph("<b>AFP = UFP &times; VAF</b>", table_cell_bold),
            Paragraph("AFP = 214 &times; 1.29", table_cell),
            Paragraph("<font color='#047857'><b>AFP = 276.06 PF</b></font>", table_cell_bold),
        ],
    ]
    f_table = Table(formula_data, colWidths=[150, 204, 150])
    f_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ALIGN', (2, 1), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(f_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 3: ESTIMACIÓN DE ESFUERZO, PRODUCTIVIDAD, TIEMPO Y COSTOS
    # =========================================================================
    story.append(Paragraph("3. Estimación de Esfuerzo (Horas-Hombre), Productividad y Costo", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "A partir de los <b>276.06 Puntos de Función Ajustados (AFP)</b>, se estima el esfuerzo real de desarrollo "
        "utilizando el ratio estándar de la industria para frameworks modernos de alto nivel (Laravel + Vue.js):",
        body_style
    ))

    esfuerzo_data = [
        [
            Paragraph("<b>Parámetro de Estimación</b>", table_header),
            Paragraph("<b>Métrica / Factor de Conversión</b>", table_header),
            Paragraph("<b>Cálculo Matemático</b>", table_header),
            Paragraph("<b>Valor Final del Proyecto</b>", table_header),
        ],
        [
            Paragraph("<b>Líneas de Código (SLOC)</b>", table_cell_bold),
            Paragraph("53 SLOC por Punto de Función (PHP + JS)", table_cell),
            Paragraph("276.06 PF &times; 53 SLOC/PF", table_cell),
            Paragraph("<b>14,631 líneas de código</b>", table_cell_bold),
        ],
        [
            Paragraph("<b>Esfuerzo en Horas-Hombre (HH)</b>", table_cell_bold),
            Paragraph("1.5 Horas por Punto de Función (Equipo Ágil)", table_cell),
            Paragraph("276.06 PF &times; 1.5 HH/PF", table_cell),
            Paragraph("<b>414.09 Horas-Hombre</b>", table_cell_bold),
        ],
        [
            Paragraph("<b>Distribución por Desarrollador</b>", table_cell_bold),
            Paragraph("Equipo de 3 Desarrolladores a tiempo parcial", table_cell),
            Paragraph("414.09 HH / 3 integrantes", table_cell),
            Paragraph("<b>138.03 HH / integrante</b>", table_cell),
        ],
        [
            Paragraph("<b>Tiempo de Desarrollo (TDEV)</b>", table_cell_bold),
            Paragraph("23 horas semanales por integrante", table_cell),
            Paragraph("138.03 HH / 23 h-semanales", table_cell),
            Paragraph("<b>6 semanas (3 Sprints)</b>", table_cell_bold),
        ],
        [
            Paragraph("<b>Costo Estimado de Desarrollo</b>", table_cell_bold),
            Paragraph("Tarifa estándar: Bs. 80.00 / Hora-Hombre", table_cell),
            Paragraph("414.09 HH &times; Bs. 80.00", table_cell),
            Paragraph("<font color='#047857'><b>Bs. 33,127.20</b></font>", table_cell_bold),
        ],
    ]
    esf_table = Table(esfuerzo_data, colWidths=[120, 130, 134, 120])
    esf_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(esf_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 4: ESTIMACIÓN ÁGIL POR STORY POINTS (FIBONACCI)
    # =========================================================================
    story.append(Paragraph("4. Estimación Ágil por Story Points y Velocidad del Equipo Scrum", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Como complemento ágil al modelo formal de Albrecht, las 9 Historias de Usuario fueron estimadas en "
        "<b>Story Points (Puntos de Historia)</b> utilizando la técnica de <i>Planning Poker</i> bajo la secuencia de Fibonacci:",
        body_style
    ))

    sp_data = [
        [
            Paragraph("<b>Historia de Usuario</b>", table_header),
            Paragraph("<b>Módulo y Alcance Funcional</b>", table_header),
            Paragraph("<b>Story Points</b>", table_header),
            Paragraph("<b>Sprint Asignado</b>", table_header),
            Paragraph("<b>Responsable Principal</b>", table_header),
        ],
        [Paragraph("<b>HU-001</b>", code_style), Paragraph("Gestión de Usuarios, Roles y Permisos RBAC", table_cell), Paragraph("5 SP", table_cell_bold), Paragraph("Sprint 1", table_cell), Paragraph("Carlos D. Ugarte", table_cell)],
        [Paragraph("<b>HU-002</b>", code_style), Paragraph("Expediente de Clientes KYC y Documentación", table_cell), Paragraph("5 SP", table_cell_bold), Paragraph("Sprint 1", table_cell), Paragraph("Carlos D. Ugarte", table_cell)],
        [Paragraph("<b>HU-003</b>", code_style), Paragraph("Autenticación Biométrica WebAuthn FIDO2", table_cell), Paragraph("8 SP", table_cell_bold), Paragraph("Sprint 2", table_cell), Paragraph("Juan E. Cordero", table_cell)],
        [Paragraph("<b>HU-004</b>", code_style), Paragraph("Apertura y Parametrización de Cuentas", table_cell), Paragraph("5 SP", table_cell_bold), Paragraph("Sprint 1", table_cell), Paragraph("Carlos D. Ugarte", table_cell)],
        [Paragraph("<b>HU-005</b>", code_style), Paragraph("Depósitos en Ventanilla con Bloqueo ACID", table_cell), Paragraph("8 SP", table_cell_bold), Paragraph("Sprint 2", table_cell), Paragraph("Benjamín Yucra", table_cell)],
        [Paragraph("<b>HU-006</b>", code_style), Paragraph("Retiros con Biometría y Límite Diario", table_cell), Paragraph("8 SP", table_cell_bold), Paragraph("Sprint 2", table_cell), Paragraph("Benjamín Yucra", table_cell)],
        [Paragraph("<b>HU-007</b>", code_style), Paragraph("Banca Digital y Transferencias en Línea", table_cell), Paragraph("7 SP", table_cell_bold), Paragraph("Sprint 3", table_cell), Paragraph("Juan E. Cordero", table_cell)],
        [Paragraph("<b>HU-008</b>", code_style), Paragraph("Simulador y Amortización de Préstamos", table_cell), Paragraph("8 SP", table_cell_bold), Paragraph("Sprint 3", table_cell), Paragraph("Benjamín Yucra", table_cell)],
        [Paragraph("<b>HU-009</b>", code_style), Paragraph("Auditoría Forense y Bitácora Transaccional", table_cell), Paragraph("5 SP", table_cell_bold), Paragraph("Sprint 3", table_cell), Paragraph("Carlos D. Ugarte", table_cell)],
        [
            Paragraph("<b>TOTAL STORY POINTS</b>", table_cell_bold),
            Paragraph("<b>Velocidad Promedio del Equipo: 19.67 SP / Sprint</b>", table_cell),
            Paragraph("<font color='#047857'><b>59 SP</b></font>", table_cell_bold),
            Paragraph("<b>3 Sprints</b>", table_cell),
            Paragraph("<b>Equipo Completo</b>", table_cell),
        ],
    ]
    sp_table = Table(sp_data, colWidths=[65, 175, 75, 75, 114])
    sp_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -2), [colors.white, colors.HexColor("#f8fafc")]),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor("#eff6ff")),
        ('ALIGN', (2, 1), (3, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(sp_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 5: MATRIZ DE TRAZABILIDAD INTEGRAL DE GESTIÓN
    # =========================================================================
    story.append(Paragraph("5. Matriz de Trazabilidad de Gestión (Jira vs Puntos de Función)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Demuestra la coherencia entre las tareas técnicas gestionadas en Jira, los componentes contados en el método FPA "
        "y el esfuerzo real ejecutado por cada integrante:",
        body_style
    ))

    traz_gest_data = [
        [
            Paragraph("<b>Épica en Jira</b>", table_header),
            Paragraph("<b>Historia de Usuario</b>", table_header),
            Paragraph("<b>Componente FPA</b>", table_header),
            Paragraph("<b>Esfuerzo Jira</b>", table_header),
            Paragraph("<b>Responsable y Verificación</b>", table_header),
        ],
        [
            Paragraph("EPIC-01: Seguridad & RBAC", table_cell_bold),
            Paragraph("HU-001 (Usuarios)", table_cell),
            Paragraph("EI (4 PF) + ILF (10 PF)", table_cell),
            Paragraph("24 horas", table_cell),
            Paragraph("Carlos Ugarte / Benjamín Yucra", table_cell),
        ],
        [
            Paragraph("EPIC-02: Expediente Clientes", table_cell_bold),
            Paragraph("HU-002 y HU-004", table_cell),
            Paragraph("EI (8 PF) + ILF (10 PF)", table_cell),
            Paragraph("22 horas", table_cell),
            Paragraph("Carlos D. Ugarte", table_cell),
        ],
        [
            Paragraph("EPIC-03: Biometría FIDO2", table_cell_bold),
            Paragraph("HU-003 (WebAuthn)", table_cell),
            Paragraph("EI (6 PF) + EIF (10 PF)", table_cell),
            Paragraph("28 horas", table_cell),
            Paragraph("Juan E. Cordero", table_cell),
        ],
        [
            Paragraph("EPIC-04: Núcleo Ventanilla", table_cell_bold),
            Paragraph("HU-005 y HU-006", table_cell),
            Paragraph("EI (12 PF) + EO (12 PF) + ILF (15 PF)", table_cell),
            Paragraph("34 horas", table_cell),
            Paragraph("Benjamín Yucra", table_cell),
        ],
        [
            Paragraph("EPIC-05: Créditos y Préstamos", table_cell_bold),
            Paragraph("HU-008 (Amortización)", table_cell),
            Paragraph("EI (6 PF) + EO (7 PF) + ILF (10 PF)", table_cell),
            Paragraph("28 horas", table_cell),
            Paragraph("Benjamín Yucra / Juan Cordero", table_cell),
        ],
        [
            Paragraph("EPIC-06: Auditoría & Reportes", table_cell_bold),
            Paragraph("HU-009 (Bitácora)", table_cell),
            Paragraph("EO (5 PF) + ILF (10 PF)", table_cell),
            Paragraph("18 horas", table_cell),
            Paragraph("Carlos D. Ugarte", table_cell),
        ],
    ]
    tg_table = Table(traz_gest_data, colWidths=[110, 105, 115, 65, 109])
    tg_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(tg_table)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF generado exitosamente: {filename}")

if __name__ == "__main__":
    target_path = "Documento_Estimacion_y_Gestion_Jira_Puntos_Funcion_Sistema_Bancario.pdf"
    build_pdf(target_path)
    
    locations = [
        r"c:\xampp\htdocs\sistemaBancario",
        r"c:\xampp\htdocs\sistemaBancario\public",
        r"c:\xampp\htdocs\Bancario",
        r"c:\xampp\htdocs\Bancario\public",
    ]
    
    current_abs = os.path.abspath(target_path)
    for loc in locations:
        if os.path.exists(loc):
            dst = os.path.join(loc, target_path)
            if os.path.abspath(dst) != current_abs:
                try:
                    shutil.copy(current_abs, dst)
                    print(f"Copiado a: {dst}")
                except Exception as e:
                    print(f"Aviso en copia a {dst}: {e}")
