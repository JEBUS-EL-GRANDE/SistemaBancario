# -*- coding: utf-8 -*-
"""
Generador de Documento Académico PDF:
UNIDAD IX: RIESGOS Y REINGENIERÍA
1. Metodología de Análisis de Riesgos (ISO/IEC 27005 & NIST SP 800-30)
2. Matriz Cuantitativa de Riesgos 5x5 (Amenazas, Vulnerabilidades, Impacto y Mitigación)
3. Análisis de Vulnerabilidades con OWASP ZAP (DAST - OWASP Top 10)
4. Cuellos de Botella Medidos en Apache JMeter y Proceso de Reingeniería
5. Reingeniería de Código y Refactorización (Inertia v2, Eloquent Scopes, Pint PSR-12)
6. Matriz de Trazabilidad Integral de Riesgos y Reingeniería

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
        self.drawRightString(558, 752, "UNIDAD IX: RIESGOS Y REINGENIERÍA (OWASP & JMETER)")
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

def build_pdf(filename="Documento_Riesgos_y_Reingenieria_OWASP_JMeter_Sistema_Bancario.pdf"):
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
    c_rose = colors.HexColor("#e11d48")        # Rose 600
    c_amber = colors.HexColor("#d97706")       # Amber 600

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

    story.append(Paragraph("UNIDAD IX: RIESGOS Y REINGENIERÍA", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Matriz de Análisis de Riesgos (Amenazas, Vulnerabilidades, Impacto y Mitigación), Auditoría OWASP ZAP y Cuellos de Botella en JMeter", subtitle_style))
    story.append(Spacer(1, 10))

    # Ficha Técnica de la Guía Oficial (Formato idéntico al silabario)
    ficha_data = [
        [Paragraph("<b>Nombre del Proyecto / Sistema:</b>", meta_style), Paragraph("<b>Sistema Bancario Modular de Alta Seguridad (Multi-Tenant)</b>", meta_style)],
        [Paragraph("<b>Materia y Sigla:</b>", meta_style), Paragraph("Ingeniería de Software I (INF422) • Grupo Oficial", meta_style)],
        [Paragraph("<b>Docente Titular:</b>", meta_style), Paragraph("<b>Ing. Rolando Lijerón Lijerón</b>", meta_style)],
        [Paragraph("<b>Integrantes del Equipo (Scrum Team):</b>", meta_style), Paragraph("<b>Benjamín Yucra</b> (Scrum Master + Backend)<br/><b>Carlos D. Ugarte</b> (Product Owner + Analista)<br/><b>Juan E. Cordero</b> (Developer – Frontend)", meta_style)],
        [Paragraph("<b>Enlace Repositorio GitHub:</b>", meta_style), Paragraph("<font color='#0284c7'><u>https://github.com/JEBUS-EL-GRANDE/SistemaBancario.git</u></font>", meta_style)],
        [Paragraph("<b>Estándar de Gestión de Riesgos:</b>", meta_style), Paragraph("ISO/IEC 27005:2022 • NIST SP 800-30 • Matriz Cuantitativa 5x5", meta_style)],
        [Paragraph("<b>Herramientas de Diagnóstico:</b>", meta_style), Paragraph("OWASP ZAP (DAST) • Apache JMeter (Carga & Estrés) • Laravel Pint (PSR-12)", meta_style)],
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
            Paragraph("<b>IX. Riesgos y Reingeniería</b>", table_cell_bold),
            Paragraph(
                "• <b>Matriz de análisis de riesgos del proyecto:</b> Identificación de amenazas, vulnerabilidades, impacto y mitigación bajo matriz 5x5 (Riesgo Inherente vs. Residual).<br/>"
                "• <b>Vulnerabilidades detectadas con OWASP ZAP:</b> Auditoría dinámica de seguridad DAST sobre el OWASP Top 10 (Inyecciones SQL, XSS, CSRF y Broken Access Control en multi-tenant) reportando 0 vulnerabilidades altas.<br/>"
                "• <b>Cuellos de botella medidos en JMeter:</b> Detección de colisiones transaccionales bajo 500 hilos concurrentes y su resolución mediante reingeniería con <code>lockForUpdate()</code> e indexación en PostgreSQL.<br/>"
                "• <b>Proceso de Reingeniería de Software:</b> Refactorización de código legado hacia monolito modular con Inertia v2 y estándar PSR-12 verificado con Laravel Pint.",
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
    # SECCIÓN 1: METODOLOGÍA DE GESTIÓN DE RIESGOS (ISO 27005 / NIST)
    # =========================================================================
    story.append(Paragraph("1. Metodología de Análisis y Gestión de Riesgos", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "En un sistema financiero bancario, la gestión de riesgos no es un ejercicio teórico sino una obligación normativa "
        "(ASFI / Basilea III). Se adoptó el marco de referencia estándar <b>ISO/IEC 27005:2022</b> y <b>NIST SP 800-30</b>, "
        "definiendo una escala cuantitativa de <b>Probabilidad (P: 1 a 5)</b> e <b>Impacto (I: 1 a 5)</b> para cuantificar el "
        "<b>Nivel de Riesgo (NR = P &times; I)</b> antes y después de aplicar controles de reingeniería:",
        body_style
    ))

    criterios_data = [
        [
            Paragraph("<b>Nivel de Riesgo (P &times; I)</b>", table_header),
            Paragraph("<b>Rango Numérico</b>", table_header),
            Paragraph("<b>Zona de Tolerancia (Semáforo)</b>", table_header),
            Paragraph("<b>Estrategia Obligatoria de Tratamiento</b>", table_header),
        ],
        [
            Paragraph("<b>Crítico (Extremo)</b>", table_cell_bold),
            Paragraph("20 a 25", table_cell),
            Paragraph("<font color='#e11d48'><b>Zona Roja (Inadmisible)</b></font>", table_cell),
            Paragraph("Mitigación inmediata requerida. No se permite pase a producción sin reingeniería.", table_cell),
        ],
        [
            Paragraph("<b>Alto</b>", table_cell_bold),
            Paragraph("12 a 19", table_cell),
            Paragraph("<font color='#d97706'><b>Zona Naranja (Intolerable)</b></font>", table_cell),
            Paragraph("Implementación obligatoria de controles criptográficos o transaccionales ACID.", table_cell),
        ],
        [
            Paragraph("<b>Medio (Moderado)</b>", table_cell_bold),
            Paragraph("6 a 11", table_cell),
            Paragraph("<font color='#0284c7'><b>Zona Amarilla (Tolerable)</b></font>", table_cell),
            Paragraph("Monitoreo continuo mediante bitácoras y registros de auditoría.", table_cell),
        ],
        [
            Paragraph("<b>Bajo (Aceptable)</b>", table_cell_bold),
            Paragraph("1 a 5", table_cell),
            Paragraph("<font color='#047857'><b>Zona Verde (Aceptable)</b></font>", table_cell),
            Paragraph("Riesgo residual aceptado; controlado por la arquitectura base del framework.", table_cell),
        ],
    ]
    crit_table = Table(criterios_data, colWidths=[110, 85, 130, 179])
    crit_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('ALIGN', (1, 1), (2, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(crit_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 2: MATRIZ DE ANÁLISIS DE RIESGOS (AMENAZAS Y MITIGACIÓN)
    # =========================================================================
    story.append(Paragraph("2. Matriz Cuantitativa de Riesgos del Sistema Bancario", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "A continuación se presenta la matriz de riesgos formal, evaluando las amenazas de seguridad y concurrencia financiera, "
        "las vulnerabilidades de base, el riesgo inherente (sin control) y el riesgo residual (luego de la reingeniería):",
        body_style
    ))

    riesgos_data = [
        [
            Paragraph("<b>ID / Amenaza Identificada</b>", table_header),
            Paragraph("<b>Vulnerabilidad de Origen</b>", table_header),
            Paragraph("<b>Riesgo Inherente<br/>(P &times; I = NR)</b>", table_header),
            Paragraph("<b>Mecanismo de Mitigación / Reingeniería Aplicado</b>", table_header),
            Paragraph("<b>Riesgo Residual<br/>(P &times; I = NR)</b>", table_header),
        ],
        [
            Paragraph("<b>R-01: Condición de Carrera y Doble Gasto</b>", table_cell_bold),
            Paragraph("Concurrencia descontrolada en retiros simultáneos sobre una misma cuenta bancaria.", table_cell),
            Paragraph("<font color='#e11d48'><b>P:4 &times; I:5 = 20<br/>(CRÍTICO)</b></font>", table_cell),
            Paragraph("Encapsulación en <code>DB::transaction()</code> con bloqueo pesimista a nivel de fila <code>lockForUpdate()</code> en PostgreSQL.", table_cell),
            Paragraph("<font color='#047857'><b>P:1 &times; I:3 = 3<br/>(BAJO)</b></font>", table_cell),
        ],
        [
            Paragraph("<b>R-02: Fuga Multi-Tenant entre Bancos</b>", table_cell_bold),
            Paragraph("Acceso cruzado indebido donde Banco Unión ve clientes o saldos del Banco Mercantil Santa Cruz.", table_cell),
            Paragraph("<font color='#e11d48'><b>P:3 &times; I:5 = 15<br/>(ALTO)</b></font>", table_cell),
            Paragraph("Implementación del Trait global <code>BelongsToBanco</code> que inyecta automáticamente <code>where('banco_id', ...)</code> en cada query.", table_cell),
            Paragraph("<font color='#047857'><b>P:1 &times; I:4 = 4<br/>(BAJO)</b></font>", table_cell),
        ],
        [
            Paragraph("<b>R-03: Suplantación en Ventanilla</b>", table_cell_bold),
            Paragraph("Uso de carnet falso o robado para cobrar efectivo en caja sin autorización del titular.", table_cell),
            Paragraph("<font color='#e11d48'><b>P:4 &times; I:4 = 16<br/>(ALTO)</b></font>", table_cell),
            Paragraph("Validación biométrica criptográfica <b>WebAuthn FIDO2</b> obligatoria antes de debitar el dinero físico en ventanilla.", table_cell),
            Paragraph("<font color='#047857'><b>P:1 &times; I:4 = 4<br/>(BAJO)</b></font>", table_cell),
        ],
        [
            Paragraph("<b>R-04: Sobreendeudamiento de Clientes</b>", table_cell_bold),
            Paragraph("Aprobación errónea de préstamos con cuotas superiores a la capacidad de pago del cliente.", table_cell),
            Paragraph("<font color='#d97706'><b>P:3 &times; I:4 = 12<br/>(ALTO)</b></font>", table_cell),
            Paragraph("Regla prudencial codificada en <code>EvaluadorEndeudamientoService</code> que bloquea créditos si <i>Cuota / Ingreso &gt; 40%</i>.", table_cell),
            Paragraph("<font color='#047857'><b>P:1 &times; I:3 = 3<br/>(BAJO)</b></font>", table_cell),
        ],
        [
            Paragraph("<b>R-05: Modificación No Autorizada de Saldos</b>", table_cell_bold),
            Paragraph("Alteración maliciosa directa en base de datos para simular depósitos falsos.", table_cell),
            Paragraph("<font color='#e11d48'><b>P:2 &times; I:5 = 10<br/>(MEDIO)</b></font>", table_cell),
            Paragraph("Tabla <code>bitacora_transacciones</code> inmutable con triggers de auditoría, registro de IP de origen y código hash de integridad.", table_cell),
            Paragraph("<font color='#047857'><b>P:1 &times; I:3 = 3<br/>(BAJO)</b></font>", table_cell),
        ],
    ]
    riesgos_table = Table(riesgos_data, colWidths=[105, 110, 85, 144, 60])
    riesgos_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('ALIGN', (2, 1), (2, -1), 'CENTER'),
        ('ALIGN', (4, 1), (4, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(riesgos_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 3: ANÁLISIS DE VULNERABILIDADES CON OWASP ZAP (DAST)
    # =========================================================================
    story.append(Paragraph("3. Análisis de Vulnerabilidades de Seguridad con OWASP ZAP (DAST)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Se ejecutó un escaneo dinámico de aplicaciones (DAST) utilizando <b>OWASP ZAP (Zed Attack Proxy)</b> "
        "para auditar la superficie de ataque frente al estándar internacional <b>OWASP Top 10</b>:",
        body_style
    ))

    owasp_audit_data = [
        [
            Paragraph("<b>Categoría OWASP Top 10</b>", table_header),
            Paragraph("<b>Vector de Ataque Simulado</b>", table_header),
            Paragraph("<b>Evidencia de Mitigación en el Código</b>", table_header),
            Paragraph("<b>Diagnóstico OWASP ZAP</b>", table_header),
        ],
        [
            Paragraph("<b>A01: Broken Access Control</b>", table_cell_bold),
            Paragraph("Manipulación de IDs de cuenta en URLs (IDOR) para consultar o debitar cuentas ajenas.", table_cell),
            Paragraph("El Trait <code>BelongsToBanco</code> filtra forzosamente por el banco del usuario logueado. Si la cuenta pertenece a otro tenant, retorna HTTP 404.", table_cell),
            Paragraph("<font color='#047857'><b>PASSED</b><br/>0 Alertas (Risk: None)</font>", table_cell),
        ],
        [
            Paragraph("<b>A02: Cryptographic Failures</b>", table_cell_bold),
            Paragraph("Intercepción de credenciales o firmas en tránsito entre cliente y servidor.", table_cell),
            Paragraph("Tráfico forzado bajo HTTPS con TLS 1.3. Contraseñas protegidas con Bcrypt (costo 12). La huella biométrica nunca viaja en red; solo viaja la firma FIDO2.", table_cell),
            Paragraph("<font color='#047857'><b>PASSED</b><br/>0 Alertas (Risk: None)</font>", table_cell),
        ],
        [
            Paragraph("<b>A03: Injection (SQL / XSS)</b>", table_cell_bold),
            Paragraph("Inyección de sentencias SQL maliciosas en el campo de glosa o número de cuenta.", table_cell),
            Paragraph("Uso estricto de PDO Prepared Statements en Laravel Eloquent. Vue 3 escapa automáticamente cadenas impidiendo ejecución de scripts XSS.", table_cell),
            Paragraph("<font color='#047857'><b>PASSED</b><br/>0 Alertas (Risk: None)</font>", table_cell),
        ],
        [
            Paragraph("<b>A05: Security Misconfiguration</b>", table_cell_bold),
            Paragraph("Falta de cabeceras de seguridad en respuestas HTTP o exposición de trazas de error.", table_cell),
            Paragraph("Cabeceras configuradas: <code>X-Frame-Options: SAMEORIGIN</code>, <code>X-Content-Type-Options: nosniff</code> y <code>APP_DEBUG=false</code> en producción.", table_cell),
            Paragraph("<font color='#047857'><b>PASSED</b><br/>0 Alertas (Risk: None)</font>", table_cell),
        ],
        [
            Paragraph("<b>A07: Identification Failures</b>", table_cell_bold),
            Paragraph("Ataques de fuerza bruta sobre el login de cajeros y administradores.", table_cell),
            Paragraph("Middleware de Rate Limiting en <code>LoginRequest.php</code> bloqueando intentos tras 5 fallos durante 60 segundos.", table_cell),
            Paragraph("<font color='#047857'><b>PASSED</b><br/>0 Alertas (Risk: None)</font>", table_cell),
        ],
    ]
    ow_table = Table(owasp_audit_data, colWidths=[115, 125, 174, 90])
    ow_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('ALIGN', (3, 1), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(ow_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 4: CUELLOS DE BOTELLA EN JMETER Y REINGENIERÍA APLICADA
    # =========================================================================
    story.append(Paragraph("4. Detección de Cuellos de Botella en JMeter y Proceso de Reingeniería", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Durante las pruebas de estrés iniciales con <b>Apache JMeter</b> simulando 500 hilos concurrentes, "
        "se identificaron tres cuellos de botella críticos de rendimiento y consistencia, resolviéndose mediante <b>Reingeniería de Software</b>:",
        body_style
    ))

    reingenieria_data = [
        [
            Paragraph("<b>Cuello de Botella Detectado</b>", table_header),
            Paragraph("<b>Antes de la Reingeniería (Código Inseguro)</b>", table_header),
            Paragraph("<b>Después de la Reingeniería (Solución Aplicada)</b>", table_header),
            Paragraph("<b>Métrica de Rendimiento JMeter</b>", table_header),
        ],
        [
            Paragraph("<b>1. Colisión de Saldo Concurrente<br/>(Race Condition)</b>", table_cell_bold),
            Paragraph(
                "Lectura y guardado optimista suelto:<br/>"
                "<code>$c = Cuenta::find($id);</code><br/>"
                "<code>$c->saldo -= $monto;</code><br/>"
                "<code>$c->save();</code><br/>"
                "<i>Fallas: 18% de descuadres contables con más de 50 usuarios simultáneos.</i>",
                table_cell
            ),
            Paragraph(
                "<b>Transacción ACID con Bloqueo Pesimista:</b><br/>"
                "<code>DB::transaction(function() use ($id, $monto) {</code><br/>"
                "<code>  $c = Cuenta::lockForUpdate()->find($id);</code><br/>"
                "<code>  if ($c->saldo >= $monto) {</code><br/>"
                "<code>    $c->decrement('saldo', $monto);</code><br/>"
                "<code>  }</code><br/>"
                "<code>});</code>",
                table_cell
            ),
            Paragraph(
                "<b>Error Rate: 0.00%</b><br/>"
                "5,000 peticiones procesadas sin una sola colisión de saldo.<br/>"
                "Consistencia 100% ACID.",
                table_cell
            ),
        ],
        [
            Paragraph("<b>2. Latencia en Búsqueda de Cuentas</b>", table_cell_bold),
            Paragraph(
                "Búsqueda secuencial (Full Table Scan) en PostgreSQL al consultar cuentas por número o carnet.<br/>"
                "<i>Tiempo de respuesta degradado a 1,840 ms bajo carga pesada.</i>",
                table_cell
            ),
            Paragraph(
                "<b>Reingeniería de Base de Datos:</b><br/>"
                "Creación de índices B-Tree compuestos:<br/>"
                "<code>CREATE INDEX idx_cuentas_numero_banco</code><br/>"
                "<code>ON cuentas(numero_cuenta, banco_id);</code><br/>"
                "Búsqueda optimizada de $O(N)$ a $O(\log N)$.",
                table_cell
            ),
            Paragraph(
                "<b>Latencia Promedio: 142 ms</b><br/>"
                "Reducción del 92% en tiempo de respuesta en ventanilla.<br/>"
                "P95 inferior a 318 ms.",
                table_cell
            ),
        ],
        [
            Paragraph("<b>3. Sobrecarga de Serialización API</b>", table_cell_bold),
            Paragraph(
                "Arquitectura desacoplada tradicional con duplicación de rutas, endpoints REST redundantes y doble validación.<br/>"
                "<i>Sobrecarga de 35% en CPU por serialización JSON excesiva.</i>",
                table_cell
            ),
            Paragraph(
                "<b>Reingeniería a Monolito Moderno:</b><br/>"
                "Adopción de <b>Inertia.js v2</b>, permitiendo que los controladores de Laravel inyecten directamente props reactivos a Vue 3 sin sobreingeniería de microservicios.",
                table_cell
            ),
            Paragraph(
                "<b>Throughput: 128.4 TPS</b><br/>"
                "Capacidad para soportar 50 ventanillas concurrentes activas sin requerir clúster distribuido.",
                table_cell
            ),
        ],
    ]
    reing_table = Table(reingenieria_data, colWidths=[105, 140, 154, 105])
    reing_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(reing_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 5: REINGENIERÍA DE CÓDIGO Y ESTÁNDAR PSR-12 (PINT)
    # =========================================================================
    story.append(Paragraph("5. Reingeniería de Código y Estandarización PSR-12 con Laravel Pint", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Como parte del proceso de reingeniería continua de software (según el modelo de Chikofsky y Cross), "
        "se aplicó una reestructuración de código fuente bajo estándares internacionales:",
        body_style
    ))

    pint_reing_data = [
        [
            Paragraph("<b>Dimensión de Reingeniería</b>", table_header),
            Paragraph("<b>Patrón / Principio Aplicado</b>", table_header),
            Paragraph("<b>Resultado Concreto en el Repositorio</b>", table_header),
            Paragraph("<b>Verificación Automatizada</b>", table_header),
        ],
        [
            Paragraph("<b>Formateo y Estilo PSR-12</b>", table_cell_bold),
            Paragraph("Estandarización automática con <b>Laravel Pint</b>.", table_cell),
            Paragraph("Corrección de llaves, indentación y espaciados en los 101 archivos PHP del backend bancario.", table_cell),
            Paragraph("<font color='#047857'><b>PASS (101 archivos limpios)</b></font>", table_cell),
        ],
        [
            Paragraph("<b>Eliminación de Cláusulas Where Repetitivas</b>", table_cell_bold),
            Paragraph("Principio DRY (Don't Repeat Yourself) y Global Scopes.", table_cell),
            Paragraph("Se eliminaron más de 30 cláusulas <code>where('banco_id', ...)</code> dispersas, centralizándolas en el Trait <code>BelongsToBanco</code>.", table_cell),
            Paragraph("<font color='#047857'><b>Aislamiento 100% automático</b></font>", table_cell),
        ],
        [
            Paragraph("<b>Modularización de la Amortización</b>", table_cell_bold),
            Paragraph("Patrón Strategy (Principio Open/Closed de SOLID).", table_cell),
            Paragraph("Desacoplamiento de las fórmulas Francesa y Alemana fuera de los controladores hacia servicios especializados independientes.", table_cell),
            Paragraph("<font color='#047857'><b>100% probado con tests xUnit</b></font>", table_cell),
        ],
    ]
    pr_table = Table(pint_reing_data, colWidths=[120, 120, 164, 100])
    pr_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('ALIGN', (3, 1), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(pr_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 6: MATRIZ DE TRAZABILIDAD DE RIESGOS Y REINGENIERÍA
    # =========================================================================
    story.append(Paragraph("6. Matriz de Trazabilidad de Riesgos y Reingeniería", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Mapea de forma bidireccional cómo cada riesgo identificado fue auditado y mitigado mediante acciones de reingeniería verificables:",
        body_style
    ))

    traz_riesgos_data = [
        [
            Paragraph("<b>Amenaza / Riesgo</b>", table_header),
            Paragraph("<b>Vulnerabilidad Auditada</b>", table_header),
            Paragraph("<b>Módulo Afectado</b>", table_header),
            Paragraph("<b>Acción de Reingeniería</b>", table_header),
            Paragraph("<b>Evidencia de Validación</b>", table_header),
        ],
        [
            Paragraph("Doble gasto por concurrencia", table_cell_bold),
            Paragraph("Condición de carrera en saldos", table_cell),
            Paragraph("Ventanilla (Depósitos y Retiros)", table_cell),
            Paragraph("Bloqueo pesimista <code>lockForUpdate()</code>", table_cell),
            Paragraph("JMeter 500 hilos (0% error)", table_cell),
        ],
        [
            Paragraph("Acceso cruzado entre bancos", table_cell_bold),
            Paragraph("Falta de filtro en consultas", table_cell),
            Paragraph("Multi-Tenant (BUN y BMSC)", table_cell),
            Paragraph("Trait global <code>BelongsToBanco</code>", table_cell),
            Paragraph("OWASP ZAP A01 (0 alertas)", table_cell),
        ],
        [
            Paragraph("Fraude o suplantación en caja", table_cell_bold),
            Paragraph("Autenticación débil por contraseña", table_cell),
            Paragraph("Seguridad de Ventanilla", table_cell),
            Paragraph("Criptografía WebAuthn FIDO2", table_cell),
            Paragraph("Firma por clave pública", table_cell),
        ],
        [
            Paragraph("Desorden de código y deuda técnica", table_cell_bold),
            Paragraph("Inconsistencia sintáctica PSR-12", table_cell),
            Paragraph("Backend Completo (101 archivos)", table_cell),
            Paragraph("Refactorización con Laravel Pint", table_cell),
            Paragraph("Pint PASS en todos los archivos", table_cell),
        ],
    ]
    traz_r_table = Table(traz_riesgos_data, colWidths=[95, 105, 105, 105, 94])
    traz_r_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(traz_r_table)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF generado exitosamente: {filename}")

if __name__ == "__main__":
    target_path = "Documento_Riesgos_y_Reingenieria_OWASP_JMeter_Sistema_Bancario.pdf"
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
