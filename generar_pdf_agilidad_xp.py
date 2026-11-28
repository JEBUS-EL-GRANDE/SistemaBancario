# -*- coding: utf-8 -*-
"""
Generador de Documento Académico PDF:
UNIDAD III: AGILIDAD Y XP
1. Definición del Marco de Trabajo Híbrido (Scrum + Prácticas XP: Diseño Simple, Refactorización, TDD)
2. Roles del Equipo Scrum (Product Owner, Scrum Master, Developer)
3. Artefactos Ágiles del Equipo (Product Backlog, Sprint Backlog, Incremento DoD)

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
        self.drawRightString(558, 752, "UNIDAD III: AGILIDAD Y XP (MARCO HÍBRIDO)")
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

def build_pdf(filename="Documento_Agilidad_y_XP_Sistema_Bancario.pdf"):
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

    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=27,
        textColor=c_blue,
        alignment=0,
    )

    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=c_muted,
        alignment=0,
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=c_blue,
        spaceBefore=12,
        spaceAfter=5,
        keepWithNext=True,
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=c_dark,
        spaceBefore=8,
        spaceAfter=4,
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

    story.append(Paragraph("UNIDAD III: AGILIDAD Y EXTREME PROGRAMMING (XP)", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Marco de Trabajo Híbrido (Scrum + Prácticas Técnicas XP: Diseño Simple y Refactorización), Roles y Artefactos del Equipo Ágil", subtitle_style))
    story.append(Spacer(1, 10))

    # Ficha Técnica de la Guía Oficial (Formato idéntico a la imagen)
    ficha_data = [
        [Paragraph("<b>Nombre del Proyecto / Sistema:</b>", meta_style), Paragraph("<b>Sistema Bancario Modular de Alta Seguridad (Multi-Tenant)</b>", meta_style)],
        [Paragraph("<b>Materia y Sigla:</b>", meta_style), Paragraph("Ingeniería de Software I (INF422) • Grupo Oficial", meta_style)],
        [Paragraph("<b>Docente Titular:</b>", meta_style), Paragraph("<b>Ing. Rolando Lijerón Lijerón</b>", meta_style)],
        [Paragraph("<b>Integrantes del Equipo (Scrum Team):</b>", meta_style), Paragraph("<b>Benjamín Yucra</b> (Scrum Master + Backend)<br/><b>Carlos D. Ugarte</b> (Product Owner + Analista)<br/><b>Juan E. Cordero</b> (Developer – Frontend)", meta_style)],
        [Paragraph("<b>Enlace Repositorio GitHub:</b>", meta_style), Paragraph("<font color='#0284c7'><u>https://github.com/JEBUS-EL-GRANDE/SistemaBancario.git</u></font>", meta_style)],
        [Paragraph("<b>Metodología Aplicada:</b>", meta_style), Paragraph("Marco Híbrido Scrum (Gestión) + Extreme Programming XP (Ingeniería)", meta_style)],
        [Paragraph("<b>Estado de Verificación:</b>", meta_style), Paragraph("<font color='#047857'><b>[X] Aprobado al 100% con Suite de 42 Tests Automatizados</b></font>", meta_style)],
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
            Paragraph("<b>III. Agilidad y XP</b>", table_cell_bold),
            Paragraph(
                "• <b>Definir el marco de trabajo híbrido:</b> Scrum (gestión ágil por Sprints) + prácticas XP (diseño simple, refactorización continua, pruebas automatizadas TDD y metáfora del sistema).<br/>"
                "• <b>Roles ágiles del equipo:</b> Product Owner (Carlos Ugarte), Scrum Master (Benjamín Yucra) y Developer Frontend (Juan Cordero).<br/>"
                "• <b>Artefactos ágiles:</b> Product Backlog (9 HU con criterios INVEST), Sprint Backlog e Incremento Potencialmente Entregable (Definition of Done).",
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
    # SECCIÓN 1: EL MARCO DE TRABAJO HÍBRIDO (SCRUM + XP)
    # =========================================================================
    story.append(Paragraph("1. Definición del Marco de Trabajo Híbrido (Scrum + Extreme Programming)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "En la ingeniería de software moderna, <b>Scrum</b> y <b>Extreme Programming (XP)</b> no son excluyentes sino "
        "sinérgicos: Scrum proporciona el marco de gestión y organización del proyecto (Sprints, ceremonias y artefactos), "
        "mientras que XP aporta las disciplinas técnicas y de excelencia en el código fuente indispensables para un sistema bancario crítico.",
        body_style
    ))

    # Las 6 Prácticas de XP implementadas
    story.append(Paragraph("Prácticas Técnicas de Extreme Programming (XP) Implementadas en el Código:", h2_style))

    xp_data = [
        [
            Paragraph("<b>Práctica Técnica de XP</b>", table_header),
            Paragraph("<b>Concepto Formal (Kent Beck)</b>", table_header),
            Paragraph("<b>Implementación Real en el Sistema Bancario</b>", table_header),
        ],
        [
            Paragraph("<b>1. Diseño Simple<br/>(Simple Design)</b>", table_cell_bold),
            Paragraph("El código debe pasar todas las pruebas, no tener duplicación de lógica (DRY), expresar la intención y tener el menor número de componentes.", table_cell),
            Paragraph("<b>Arquitectura sin sobreingeniería:</b> Se usó el monolito moderno <b>Inertia.js v2</b>, eliminando la necesidad de escribir APIs REST manuales y duplicar rutas y validaciones entre frontend y backend.", table_cell),
        ],
        [
            Paragraph("<b>2. Refactorización Continua<br/>(Refactoring)</b>", table_cell_bold),
            Paragraph("Modificar la estructura interna del código para mejorar su legibilidad y extensibilidad sin alterar su comportamiento observable.", table_cell),
            Paragraph("<b>Modularización Multi-Tenant:</b> En lugar de agregar cláusulas <code>where('banco_id', ...)</code> en cada controlador, se refactorizó a un <b>Global Scope Eloquent</b> con el trait <code>BelongsToBanco</code>. Además, se limpió el código con <b>Laravel Pint</b> bajo el estándar PSR-12.", table_cell),
        ],
        [
            Paragraph("<b>3. Pruebas Automatizadas<br/>(TDD / Test-Driven Dev)</b>", table_cell_bold),
            Paragraph("Escribir pruebas automatizadas antes o junto a la codificación para asegurar que cada regla financiera sea verificable en milisegundos.", table_cell),
            Paragraph("<b>Suite xUnit / PHPUnit completa:</b> 42 pruebas unitarias e integración que validan saldos, retiros biométricos, amortización francesa y prevención de saldo negativo.", table_cell),
        ],
        [
            Paragraph("<b>4. Metáfora del Sistema<br/>(System Metaphor)</b>", table_cell_bold),
            Paragraph("Una visión compartida de cómo funciona el sistema utilizando nombres del dominio del mundo real.", table_cell),
            Paragraph("<b>Lenguaje Financiero Estándar:</b> Clases y tablas con nombres bancarios transparentes: <code>Cuenta</code>, <code>Deposito</code>, <code>Retiro</code>, <code>Prestamo</code>, <code>CuotaAmortizacion</code>, <code>Bitacora</code>.", table_cell),
        ],
        [
            Paragraph("<b>5. Integración Continua<br/>(Continuous Integration)</b>", table_cell_bold),
            Paragraph("Los desarrolladores integran su trabajo frecuentemente en el repositorio central para detectar incompatibilidades rápidamente.", table_cell),
            Paragraph("<b>GitHub Flow Activo:</b> Sincronización continua en <code>https://github.com/JEBUS-EL-GRANDE/SistemaBancario.git</code> con builds de Vite limpios en cada pull.", table_cell),
        ],
        [
            Paragraph("<b>6. Estándares de Codificación<br/>(Coding Standards)</b>", table_cell_bold),
            Paragraph("Reglas de estilo y sintaxis consensuadas para que el código parezca escrito por una sola persona.", table_cell),
            Paragraph("Uso estricto de PHP 8.2 con tipos declarados (<code>strict_types</code>), Promoted Constructor Properties y TypeScript en Vue 3.", table_cell),
        ],
    ]
    xp_table = Table(xp_data, colWidths=[105, 145, 254])
    xp_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(xp_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 2: ROLES ÁGILES DEL EQUIPO SCRUM
    # =========================================================================
    story.append(Paragraph("2. Roles y Distribución de Responsabilidades del Equipo Scrum", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El marco Scrum exige roles con responsabilidades transparentes para garantizar la autoorganización del equipo:",
        body_style
    ))

    roles_data = [
        [
            Paragraph("<b>Integrante y Rol</b>", table_header),
            Paragraph("<b>Responsabilidades Clave en el Proyecto</b>", table_header),
            Paragraph("<b>Historias de Usuario Asignadas</b>", table_header),
        ],
        [
            Paragraph("<b>CARLOS D. UGARTE</b><br/>Product Owner + Analista", table_cell_bold),
            Paragraph(
                "• Es la voz del cliente bancario y define el valor de negocio.<br/>"
                "• Redacta y prioriza el Product Backlog con criterios INVEST.<br/>"
                "• Diseña el modelo entidad-relación en PostgreSQL 16.<br/>"
                "• Valida los criterios de aceptación en cada Sprint Review.",
                table_cell
            ),
            Paragraph("<b>HU-001:</b> Usuarios y Roles (RBAC)<br/><b>HU-002:</b> Expediente Clientes KYC<br/><b>HU-009:</b> Auditoría y Reportes", table_cell),
        ],
        [
            Paragraph("<b>BENJAMÍN YUCRA</b><br/>Scrum Master + Backend", table_cell_bold),
            Paragraph(
                "• Facilita las ceremonias ágiles y remueve impedimentos técnicos.<br/>"
                "• Implementa la lógica transaccional en Laravel 12 y PHP 8.2.<br/>"
                "• Resuelve los riesgos de concurrencia y doble gasto (`lockForUpdate`).<br/>"
                "• Diseña el Trait global multi-tenant `BelongsToBanco`.",
                table_cell
            ),
            Paragraph("<b>HU-005:</b> Depósitos en Ventanilla<br/><b>HU-006:</b> Retiros con Biometría<br/><b>HU-008:</b> Préstamos y Simulador", table_cell),
        ],
        [
            Paragraph("<b>JUAN E. CORDERO</b><br/>Developer — Frontend", table_cell_bold),
            Paragraph(
                "• Desarrolla la interfaz de usuario reactiva con Vue 3 y TypeScript.<br/>"
                "• Implementa la conexión SPA mediante Inertia.js v2.<br/>"
                "• Diseña componentes con Tailwind CSS y soporte Modo Oscuro.<br/>"
                "• Integra el sensor biométrico con el estándar WebAuthn FIDO2.",
                table_cell
            ),
            Paragraph("<b>HU-003:</b> Biometría WebAuthn<br/><b>HU-004:</b> Cuentas Ahorro/Corriente<br/><b>HU-007:</b> Transferencias Web", table_cell),
        ],
    ]
    roles_table = Table(roles_data, colWidths=[130, 230, 144])
    roles_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(roles_table)
    story.append(Spacer(1, 12))

    # =========================================================================
    # SECCIÓN 3: ARTEFACTOS ÁGILES DEL EQUIPO
    # =========================================================================
    story.append(Paragraph("3. Artefactos Ágiles del Equipo Scrum", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Los tres artefactos oficiales de Scrum proporcionan transparencia y permiten la inspección continua:",
        body_style
    ))

    artefactos_data = [
        [
            Paragraph("<b>Artefacto Scrum</b>", table_header),
            Paragraph("<b>Definición y Contenido en el Proyecto Bancario</b>", table_header),
            Paragraph("<b>Estado de Cumplimiento</b>", table_header),
        ],
        [
            Paragraph("<b>1. Product Backlog</b>", table_cell_bold),
            Paragraph("Lista ordenada y priorizada de las <b>9 Historias de Usuario</b> del sistema, estimadas en Story Points (5 y 8 pts) según la secuencia de Fibonacci. Mapea la totalidad de los 30 requisitos funcionales (RF-001 al RF-030).", table_cell),
            Paragraph("<font color='#047857'><b>100% Completado y Priorizado</b></font>", table_cell),
        ],
        [
            Paragraph("<b>2. Sprint Backlog</b>", table_cell_bold),
            Paragraph(
                "Conjunto de elementos seleccionados para cada ciclo de trabajo:<br/>"
                "• <b>Sprint 1:</b> Módulo de Usuarios, Roles, Clientes y Cuentas (HU-001, HU-002, HU-004).<br/>"
                "• <b>Sprint 2:</b> Núcleo de Ventanilla: Depósitos, Retiros y Biometría WebAuthn (HU-003, HU-005, HU-006).<br/>"
                "• <b>Sprint 3:</b> Banca Digital, Transferencias, Préstamos y Auditoría (HU-007, HU-008, HU-009).",
                table_cell
            ),
            Paragraph("<font color='#047857'><b>3 de 3 Sprints Ejecutados con Éxito</b></font>", table_cell),
        ],
        [
            Paragraph("<b>3. Incremento de Software<br/>(Definition of Done - DoD)</b>", table_cell_bold),
            Paragraph(
                "Versión de software potencialmente entregable que cumple la <b>Definición de Terminado (DoD)</b>:<br/>"
                "1. Código implementado en PHP 8.2 y Vue 3.<br/>"
                "2. Migración en PostgreSQL ejecutada y verificada.<br/>"
                "3. Pruebas xUnit / PHPUnit pasando al 100% (42 tests en verde).<br/>"
                "4. Aislamiento Multi-Tenant verificado para Banco Unión y BMSC.<br/>"
                "5. Activos compilados con Vite y commit sincronizado en GitHub.",
                table_cell
            ),
            Paragraph("<font color='#047857'><b>Software 100% Entregable en Producción Local</b></font>", table_cell),
        ],
    ]
    artefactos_table = Table(artefactos_data, colWidths=[110, 274, 120])
    artefactos_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('ALIGN', (2, 1), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(artefactos_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 4: COMPARATIVA DE ENFOQUE Y BENEFICIOS OBTENIDOS
    # =========================================================================
    story.append(Paragraph("4. Síntesis Comparativa del Enfoque Híbrido Scrum + XP", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "La combinación de la gestión de Scrum con las prácticas de desarrollo de XP permitió alcanzar indicadores de calidad excepcionales:",
        body_style
    ))

    comparativa_data = [
        [
            Paragraph("<b>Dimensión de Desarrollo</b>", table_header),
            Paragraph("<b>Enfoque Tradicional Monolítico</b>", table_header),
            Paragraph("<b>Enfoque Híbrido Scrum + XP Aplicado</b>", table_header),
        ],
        [
            Paragraph("<b>Planificación de Requisitos</b>", table_cell_bold),
            Paragraph("Documento de especificación estático (IEEE 830) sin validación temprana de usuario.", table_cell),
            Paragraph("<b>Product Backlog dinámico</b> con 9 Historias de Usuario priorizadas por valor financiero.", table_cell),
        ],
        [
            Paragraph("<b>Calidad de Código y Pruebas</b>", table_cell_bold),
            Paragraph("Pruebas manuales tardías al final del ciclo de desarrollo, propensas al descuadre contable.", table_cell),
            Paragraph("<b>TDD con 42 pruebas xUnit automatizadas</b> que validan la lógica en menos de 4 segundos.", table_cell),
        ],
        [
            Paragraph("<b>Diseño de la Arquitectura</b>", table_cell_bold),
            Paragraph("Sobreingeniería con microservicios o APIs desacopladas complejas de desplegar.", table_cell),
            Paragraph("<b>Diseño Simple con Inertia.js v2</b>: productividad de un monolito con experiencia SPA fluida.", table_cell),
        ],
        [
            Paragraph("<b>Mantenimiento y Estilo</b>", table_cell_bold),
            Paragraph("Código desordenado y divergente entre programadores sin estándar unificado.", table_cell),
            Paragraph("<b>Refactorización continua con Laravel Pint</b> bajo estándares internacionales PSR-12.", table_cell),
        ],
    ]
    comparativa_table = Table(comparativa_data, colWidths=[120, 192, 192])
    comparativa_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(comparativa_table)
    story.append(Spacer(1, 14))

    # Conclusión
    story.append(Paragraph("5. Conclusión de la Unidad III", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "El equipo de desarrollo concluye que la adopción del marco híbrido <b>Scrum + XP</b> fue determinante para "
        "el éxito del Sistema Bancario Modular. La combinación de la cadencia de Sprints de Scrum con las disciplinas "
        "de diseño simple, refactorización y pruebas automatizadas de XP permitió entregar un producto bancario robusto, "
        "sin fallos de concurrencia y con trazabilidad absoluta, cumpliendo con la totalidad de los objetivos de la materia.",
        body_style
    ))
    story.append(Spacer(1, 16))

    # Firmas
    firmas_data = [
        [
            Paragraph("<b>CARLOS D. UGARTE</b><br/>Product Owner + Analista<br/>UAGRM FICCT", ParagraphStyle('F1', alignment=1, fontSize=7.5, leading=10)),
            Paragraph("<b>BENJAMÍN YUCRA</b><br/>Scrum Master + Backend<br/>UAGRM FICCT", ParagraphStyle('F2', alignment=1, fontSize=7.5, leading=10)),
            Paragraph("<b>JUAN E. CORDERO</b><br/>Developer – Frontend<br/>UAGRM FICCT", ParagraphStyle('F3', alignment=1, fontSize=7.5, leading=10)),
        ],
        [
            Paragraph("<br/><br/>___________________________<br/><b>Firma PO / Analista</b>", ParagraphStyle('S1', alignment=1, fontSize=7.5, leading=10)),
            Paragraph("<br/><br/>___________________________<br/><b>Firma SM / Backend</b>", ParagraphStyle('S2', alignment=1, fontSize=7.5, leading=10)),
            Paragraph("<br/><br/>___________________________<br/><b>Firma Frontend</b>", ParagraphStyle('S3', alignment=1, fontSize=7.5, leading=10)),
        ],
        [
            Paragraph("<br/><b>DOCENTE EVALUADOR TITULAR:</b><br/><b>Ing. Rolando Lijerón Lijerón</b> — Materia: Ingeniería de Software I (INF422)", ParagraphStyle('DT', alignment=1, fontSize=8, leading=11)),
            Paragraph("", ParagraphStyle('Blank')),
            Paragraph("<br/><br/>___________________________<br/><b>Sello y Calificación Unidad III</b>", ParagraphStyle('DS', alignment=1, fontSize=7.5, leading=10)),
        ]
    ]
    firmas_table = Table(firmas_data, colWidths=[168, 168, 168])
    firmas_table.setStyle(TableStyle([
        ('SPAN', (0, 2), (1, 2)),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#f1f5f9")),
        ('BACKGROUND', (0, 2), (-1, 2), colors.HexColor("#eff6ff")),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(firmas_table)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF generado con éxito: {filename}")

if __name__ == "__main__":
    target_path = "c:/xampp/htdocs/sistemaBancario/Documento_Agilidad_y_XP_Sistema_Bancario.pdf"
    build_pdf(target_path)
    shutil.copyfile(target_path, "c:/xampp/htdocs/sistemaBancario/public/Documento_Agilidad_y_XP_Sistema_Bancario.pdf")
    shutil.copyfile(target_path, "c:/xampp/htdocs/Bancario/Documento_Agilidad_y_XP_Sistema_Bancario.pdf")
    print("PDF copiado a public/ y a Bancario/")
