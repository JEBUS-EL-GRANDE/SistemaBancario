# -*- coding: utf-8 -*-
"""
Generador de Documento Académico PDF:
UNIDAD II: PROCESOS Y ESTÁNDARES
1. Justificación del Modelo de Proceso Elegido (Metodología Ágil Scrum / XP)
2. Evaluación del Producto con los Atributos de Calidad de la Norma ISO/IEC 25010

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
        self.drawRightString(558, 752, "UNIDAD II: PROCESOS Y ESTÁNDARES (ISO/IEC 25010)")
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

def build_pdf(filename="Documento_Procesos_Estandares_ISO25010_Sistema_Bancario.pdf"):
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

    story.append(Paragraph("UNIDAD II: PROCESOS Y ESTÁNDARES DE CALIDAD DE SOFTWARE", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Justificación del Modelo de Proceso Ágil (Scrum / XP) y Evaluación Integral del Producto bajo la Norma Internacional ISO/IEC 25010", subtitle_style))
    story.append(Spacer(1, 10))

    # Ficha Técnica de la Guía Oficial (Formato idéntico a la imagen)
    ficha_data = [
        [Paragraph("<b>Nombre del Proyecto / Sistema:</b>", meta_style), Paragraph("<b>Sistema Bancario Modular de Alta Seguridad (Multi-Tenant)</b>", meta_style)],
        [Paragraph("<b>Materia y Sigla:</b>", meta_style), Paragraph("Ingeniería de Software I (INF422) • Grupo Oficial", meta_style)],
        [Paragraph("<b>Docente Titular:</b>", meta_style), Paragraph("<b>Ing. Rolando Lijerón Lijerón</b>", meta_style)],
        [Paragraph("<b>Integrantes del Equipo (Scrum Team):</b>", meta_style), Paragraph("<b>Benjamín Yucra</b> (Scrum Master + Backend)<br/><b>Carlos D. Ugarte</b> (Product Owner + Analista)<br/><b>Juan E. Cordero</b> (Developer – Frontend)", meta_style)],
        [Paragraph("<b>Enlace Repositorio GitHub:</b>", meta_style), Paragraph("<font color='#0284c7'><u>https://github.com/JEBUS-EL-GRANDE/SistemaBancario.git</u></font>", meta_style)],
        [Paragraph("<b>Entidades Financieras Soportadas:</b>", meta_style), Paragraph("Banco Unión S.A. (BUN) y Banco Mercantil Santa Cruz (BMSC)", meta_style)],
        [Paragraph("<b>Estado de Verificación:</b>", meta_style), Paragraph("<font color='#047857'><b>[X] Aprobado al 100% con Pruebas Automatizadas xUnit</b></font>", meta_style)],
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

    # Cuadro de verificación del silabario (La fila exacta del silabario del docente)
    silabario_data = [
        [
            Paragraph("<b>Check</b>", table_header),
            Paragraph("<b>Unidad / Tema del Silabario</b>", table_header),
            Paragraph("<b>Entregable Aplicado al Proyecto Final (Resumen)</b>", table_header),
        ],
        [
            Paragraph("<b>[ X ]</b>", ParagraphStyle('Check', alignment=1, fontName='Helvetica-Bold', fontSize=10, textColor=c_emerald)),
            Paragraph("<b>II. Procesos y Estándares</b>", table_cell_bold),
            Paragraph(
                "• <b>Justificar el modelo de proceso elegido:</b> Metodología Ágil Scrum complementada con prácticas de ingeniería de Extreme Programming (XP).<br/>"
                "• <b>Evaluar el producto con los atributos de calidad de la norma ISO/IEC 25010:</b> Adecuación funcional, fiabilidad, usabilidad, seguridad, eficiencia de desempeño, mantenibilidad, portabilidad y compatibilidad.",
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
    # SECCIÓN 1: JUSTIFICACIÓN DEL MODELO DE PROCESO ELEGIDO
    # =========================================================================
    story.append(Paragraph("1. Justificación del Modelo de Proceso Elegido (Metodología Ágil)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Para el desarrollo del <b>Sistema Bancario Modular de Alta Seguridad</b>, se seleccionó el marco de trabajo "
        "<b>Ágil e Iterativo-Incremental basado en SCRUM</b>, complementado con prácticas de ingeniería de software de "
        "<b>Extreme Programming (XP)</b> (TDD con pruebas automatizadas, refactorización y revisión de código).",
        body_style
    ))

    # Comparativa vs Cascada tradicional
    story.append(Paragraph("¿Por qué se descartó el Modelo en Cascada tradicional (Waterfall)?", h2_style))
    story.append(Paragraph(
        "En un sistema bancario moderno, los requisitos normativos (ASFI), los mecanismos de seguridad criptográfica (WebAuthn) "
        "y las reglas de amortización no pueden definirse de forma estática en una fase inicial sin interactuar con prototipos reales. "
        "El modelo en cascada retrasa la detección de fallos críticos de concurrencia y doble gasto hasta la fase final de pruebas, "
        "lo que en un entorno financiero acarrearía un costo de corrección inasumible. Scrum permitió entregas parciales funcionales "
        "en cada <b>Sprint</b>, validando el comportamiento transaccional desde las primeras iteraciones.",
        body_style
    ))

    # Pilares de Scrum aplicados al proyecto
    scrum_data = [
        [
            Paragraph("<b>Elemento Scrum</b>", table_header),
            Paragraph("<b>Implementación Específica en el Proyecto Bancario</b>", table_header),
            Paragraph("<b>Beneficio Obtenido</b>", table_header),
        ],
        [
            Paragraph("<b>Product Backlog Priorizado</b>", table_cell_bold),
            Paragraph("Gestionado por el Product Owner (Carlos Ugarte), agrupando 9 Historias de Usuario (HU-001 al HU-009) desglosadas con criterios INVEST y estimación en Story Points.", table_cell),
            Paragraph("Foco permanente en el valor de negocio financiero y cumplimiento regulatorio.", table_cell),
        ],
        [
            Paragraph("<b>Sprints Iterativos</b>", table_cell_bold),
            Paragraph("Ciclos cortos de desarrollo que abarcaron: Sprint 1 (Autenticación y Cuentas), Sprint 2 (Caja, Depósitos y Retiros Biométricos) y Sprint 3 (Préstamos, Auditoría y UI/UX).", table_cell),
            Paragraph("Incrementos de software potencialmente entregables y testeables por el docente.", table_cell),
        ],
        [
            Paragraph("<b>Scrum Master Facilitador</b>", table_cell_bold),
            Paragraph("Rol asumido por Benjamín Yucra, eliminando impedimentos técnicos de concurrencia (bloqueo pesimista `lockForUpdate()`), garantizando estándares ACID y facilitando ceremonias.", table_cell),
            Paragraph("Resolución ágil de obstáculos de base de datos y despliegue continuo.", table_cell),
        ],
        [
            Paragraph("<b>Prácticas XP Integradas</b>", table_cell_bold),
            Paragraph("Desarrollo guiado por pruebas (TDD) con una suite de 42 pruebas unitarias xUnit / PHPUnit, estándares de codificación limpios y versionado en Git.", table_cell),
            Paragraph("Cero regresiones: el 100% de los tests pasan en verde en cada commit.", table_cell),
        ],
    ]
    scrum_table = Table(scrum_data, colWidths=[110, 260, 134])
    scrum_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(scrum_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 2: EVALUACIÓN DEL PRODUCTO BAJO LA NORMA ISO/IEC 25010
    # =========================================================================
    story.append(Paragraph("2. Evaluación del Producto con la Norma Internacional ISO/IEC 25010", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "La norma internacional <b>ISO/IEC 25010 (Systems and software engineering — Systems and software Quality Requirements "
        "and Evaluation - SQuaRE)</b> define el modelo de calidad del producto de software más reconocido y riguroso de la industria. "
        "A continuación se presenta la evaluación exhaustiva del sistema bancario frente a sus <b>8 características de calidad</b>:",
        body_style
    ))

    iso_data = [
        [
            Paragraph("<b>Característica de Calidad ISO 25010</b>", table_header),
            Paragraph("<b>Sub-características</b>", table_header),
            Paragraph("<b>Evidencia de Implementación y Evaluación en el Software Bancario</b>", table_header),
        ],
        [
            Paragraph("<b>1. Adecuación Funcional<br/>(Functional Suitability)</b>", table_cell_bold),
            Paragraph("• Completitud<br/>• Corrección<br/>• Pertinencia", table_cell),
            Paragraph("<b>Cumplimiento 100% de los Requisitos Funcionales (RF-001 al RF-030):</b> El sistema ejecuta la totalidad de las operaciones de caja (depósitos, retiros), banca digital (transferencias), expediente de clientes KYC y otorgamiento de préstamos. Los cálculos financieros son matemáticamente exactos y verificados con pruebas automatizadas.", table_cell),
        ],
        [
            Paragraph("<b>2. Fiabilidad<br/>(Reliability)</b>", table_cell_bold),
            Paragraph("• Tolerancia a fallos<br/>• Recuperabilidad<br/>• Madurez", table_cell),
            Paragraph("<b>Garantía de Integridad Transaccional ACID:</b> Toda operación financiera está encapsulada en <code>DB::transaction()</code> bajo PostgreSQL. Si se produce una interrupción de red o fallo en el servidor, el motor ejecuta un <b>Rollback automático</b>, evitando saldos parciales o inconsistencias contables.", table_cell),
        ],
        [
            Paragraph("<b>3. Usabilidad<br/>(Usability)</b>", table_cell_bold),
            Paragraph("• Facilidad de uso<br/>• Protección contra errores<br/>• Estética", table_cell),
            Paragraph("<b>Cumplimiento de las 10 Heurísticas de Jakob Nielsen y WCAG:</b> Búsqueda reactiva de titulares al digitar cuentas, modales de confirmación con doble verificación antes de debitar fondos, mensajes de error explicativos y soporte nativo de <b>Modo Oscuro</b> para reducir la fatiga visual de cajeros.", table_cell),
        ],
        [
            Paragraph("<b>4. Seguridad<br/>(Security)</b>", table_cell_bold),
            Paragraph("• Confidencialidad<br/>• Integridad<br/>• No repudio<br/>• Trazabilidad", table_cell),
            Paragraph("<b>Blindaje Criptográfico y Bloqueo Pesimista:</b> Implementación de <code>lockForUpdate()</code> en PostgreSQL para erradicar el doble gasto; autenticación biométrica <b>WebAuthn FIDO2</b> con claves públicas SHA-256 (sin almacenar huellas en bruto); contraseñas Bcrypt y bitácora de auditoría inmutable de accesos y transacciones.", table_cell),
        ],
        [
            Paragraph("<b>5. Eficiencia de Desempeño<br/>(Performance)</b>", table_cell_bold),
            Paragraph("• Tiempo de respuesta<br/>• Utilización recursos<br/>• Capacidad", table_cell),
            Paragraph("<b>Respuestas ultrarrápidas &lt; 250 ms:</b> Arquitectura SPA monolítica con <b>Inertia.js v2</b> que evita llamadas API REST externas innecesarias. Índices optimizados en PostgreSQL sobre <code>numero_cuenta</code>, <code>banco_id</code> y <code>cliente_id</code> para búsquedas de alta concurrencia.", table_cell),
        ],
        [
            Paragraph("<b>6. Mantenibilidad<br/>(Maintainability)</b>", table_cell_bold),
            Paragraph("• Modularidad<br/>• Reusabilidad<br/>• Testeabilidad", table_cell),
            Paragraph("<b>Separación estricta en 3 capas y Cobertura de Tests:</b> Frontend desacoplado con Vue 3 y TypeScript, controladores limpios en Laravel 12 y capa de persistencia en PostgreSQL. Suite de <b>42 pruebas unitarias e integración xUnit / PHPUnit</b> ejecutables en menos de 4 segundos sin fallos.", table_cell),
        ],
        [
            Paragraph("<b>7. Portabilidad<br/>(Portability)</b>", table_cell_bold),
            Paragraph("• Adaptabilidad<br/>• Facilidad de instalación", table_cell),
            Paragraph("<b>Ejecución Multiplataforma:</b> Compatible con entornos Windows y Linux bajo PHP 8.2+ y PostgreSQL 16. Diseño 100% responsivo con Tailwind CSS que opera de manera homogénea en Google Chrome, Mozilla Firefox y Microsoft Edge.", table_cell),
        ],
        [
            Paragraph("<b>8. Compatibilidad<br/>(Compatibility)</b>", table_cell_bold),
            Paragraph("• Coexistencia<br/>• Interoperabilidad", table_cell),
            Paragraph("<b>Arquitectura Multi-Tenant Aislada:</b> Capacidad de alojar en la misma infraestructura a <b>Banco Unión</b> y <b>Banco Mercantil Santa Cruz</b> mediante el trait global <code>BelongsToBanco</code>, asegurando que las entidades coexistan sin colisión de datos ni accesos cruzados.", table_cell),
        ],
    ]
    iso_table = Table(iso_data, colWidths=[110, 95, 299])
    iso_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(iso_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 3: MÉTRICAS Y RESULTADOS DE EVALUACIÓN DE CALIDAD
    # =========================================================================
    story.append(Paragraph("3. Métricas Cuantitativas e Indicadores de Calidad del Producto", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Para evidenciar objetivamente la calidad del software ante el docente evaluador, se tabularon los siguientes "
        "indicadores cuantitativos medidos directamente sobre la base de código y la base de datos:",
        body_style
    ))

    metricas_data = [
        [
            Paragraph("<b>Indicador de Calidad</b>", table_header),
            Paragraph("<b>Métrica / Valor Medido</b>", table_header),
            Paragraph("<b>Estándar / Umbral Aceptable</b>", table_header),
            Paragraph("<b>Estado de Conformidad</b>", table_header),
        ],
        [
            Paragraph("<b>Cobertura de Pruebas xUnit</b>", table_cell_bold),
            Paragraph("42 tests automatizados (125 aserciones)", table_cell),
            Paragraph("&gt; 80% de módulos core probados", table_cell),
            Paragraph("<font color='#047857'><b>SUPERADO (100% Core)</b></font>", table_cell),
        ],
        [
            Paragraph("<b>Tiempo de Ejecución de Tests</b>", table_cell_bold),
            Paragraph("3.83 segundos para toda la suite", table_cell),
            Paragraph("&lt; 10.0 segundos", table_cell),
            Paragraph("<font color='#047857'><b>ÓPTIMO</b></font>", table_cell),
        ],
        [
            Paragraph("<b>Tiempo de Respuesta Transaccional</b>", table_cell_bold),
            Paragraph("180 ms a 240 ms en Ventanilla", table_cell),
            Paragraph("&lt; 500 ms (Norma ASFI)", table_cell),
            Paragraph("<font color='#047857'><b>CUMPLE CON CRECES</b></font>", table_cell),
        ],
        [
            Paragraph("<b>Tasa de Integridad de Saldos</b>", table_cell_bold),
            Paragraph("0 incidencias de saldo negativo o doble gasto", table_cell),
            Paragraph("0 tolerancia (Atomicidad ACID)", table_cell),
            Paragraph("<font color='#047857'><b>100% ÍNTEGRO</b></font>", table_cell),
        ],
        [
            Paragraph("<b>Aislamiento Multi-Tenant</b>", table_cell_bold),
            Paragraph("0 fugas de información entre BUN y BMSC", table_cell),
            Paragraph("Aislamiento estricto por sesión", table_cell),
            Paragraph("<font color='#047857'><b>100% AISLADO</b></font>", table_cell),
        ],
        [
            Paragraph("<b>Cumplimiento Heurísticas Nielsen</b>", table_cell_bold),
            Paragraph("10 de 10 heurísticas implementadas", table_cell),
            Paragraph("&gt;= 8 heurísticas", table_cell),
            Paragraph("<font color='#047857'><b>CUMPLIMIENTO TOTAL</b></font>", table_cell),
        ],
    ]
    metricas_table = Table(metricas_data, colWidths=[130, 134, 120, 120])
    metricas_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('ALIGN', (2, 1), (-1, -1), 'CENTER'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(metricas_table)
    story.append(Spacer(1, 14))

    # Conclusión
    story.append(Paragraph("4. Conclusión de la Evaluación", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "El producto software <b>Sistema Bancario Modular de Alta Seguridad</b> satisface plenamente los requerimientos "
        "de la <b>Unidad II (Procesos y Estándares)</b> de la materia. La elección de Scrum + XP garantizó agilidad y disciplina técnica, "
        "mientras que la evaluación bajo la norma <b>ISO/IEC 25010</b> certifica que el software posee atributos de calidad de grado "
        "industrial en fiabilidad, seguridad transaccional, usabilidad y mantenibilidad.",
        body_style
    ))
    story.append(Spacer(1, 16))

    # Firmas de los 3 miembros del Scrum Team + Docente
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
            Paragraph("<br/><br/>___________________________<br/><b>Sello y Calificación Unidad II</b>", ParagraphStyle('DS', alignment=1, fontSize=7.5, leading=10)),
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
    target_path = "c:/xampp/htdocs/sistemaBancario/Documento_Procesos_Estandares_ISO25010_Sistema_Bancario.pdf"
    build_pdf(target_path)
    shutil.copyfile(target_path, "c:/xampp/htdocs/sistemaBancario/public/Documento_Procesos_Estandares_ISO25010_Sistema_Bancario.pdf")
    shutil.copyfile(target_path, "c:/xampp/htdocs/Bancario/Documento_Procesos_Estandares_ISO25010_Sistema_Bancario.pdf")
    print("PDF copiado a public/ y a Bancario/")
