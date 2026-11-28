# -*- coding: utf-8 -*-
"""
Generador de Documento Académico PDF:
UNIDAD IV: REQUERIMIENTOS Y ANÁLISIS
1. Especificación de Requisitos de Software (ERS - IEEE 830 / ISO 29148)
2. Diagrama de Casos de Uso (UML) y Especificación de Casos de Uso
3. Modelo de Dominio (Domain Model UML)
4. Diagrama de Actividad (UML - Proceso Transaccional con Swimlanes)
5. Diagramas de Secuencia de Flujos Clave (UML: Depósito, Retiro Biométrico, Préstamos)
6. Matriz de Trazabilidad Integral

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
        self.drawRightString(558, 752, "UNIDAD IV: REQUERIMIENTOS Y ANÁLISIS (ERS & UML)")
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

def build_pdf(filename="Documento_Requerimientos_y_Analisis_UML_Sistema_Bancario.pdf"):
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
        fontSize=12.5,
        leading=16.5,
        textColor=c_blue,
        spaceBefore=11,
        spaceAfter=5,
        keepWithNext=True,
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13.5,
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

    story.append(Paragraph("UNIDAD IV: REQUERIMIENTOS Y ANÁLISIS", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Especificación de Requisitos (ERS), Diagrama de Casos de Uso, Modelo de Dominio, Diagrama de Actividad y Diagramas de Secuencia de Flujos Clave", subtitle_style))
    story.append(Spacer(1, 10))

    # Ficha Técnica de la Guía Oficial (Formato idéntico al silabario)
    ficha_data = [
        [Paragraph("<b>Nombre del Proyecto / Sistema:</b>", meta_style), Paragraph("<b>Sistema Bancario Modular de Alta Seguridad (Multi-Tenant)</b>", meta_style)],
        [Paragraph("<b>Materia y Sigla:</b>", meta_style), Paragraph("Ingeniería de Software I (INF422) • Grupo Oficial", meta_style)],
        [Paragraph("<b>Docente Titular:</b>", meta_style), Paragraph("<b>Ing. Rolando Lijerón Lijerón</b>", meta_style)],
        [Paragraph("<b>Integrantes del Equipo (Scrum Team):</b>", meta_style), Paragraph("<b>Benjamín Yucra</b> (Scrum Master + Backend)<br/><b>Carlos D. Ugarte</b> (Product Owner + Analista)<br/><b>Juan E. Cordero</b> (Developer – Frontend)", meta_style)],
        [Paragraph("<b>Enlace Repositorio GitHub:</b>", meta_style), Paragraph("<font color='#0284c7'><u>https://github.com/JEBUS-EL-GRANDE/SistemaBancario.git</u></font>", meta_style)],
        [Paragraph("<b>Estándar ERS Aplicado:</b>", meta_style), Paragraph("IEEE Std 830-1998 / ISO/IEC/IEEE 29148:2018 (30 RF + 18 RNF)", meta_style)],
        [Paragraph("<b>Herramientas y Modelado:</b>", meta_style), Paragraph("UML 2.5 (Casos de Uso, Clases Dominio, Actividad y Secuencia)", meta_style)],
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
            Paragraph("<b>IV. Requerimientos y Análisis</b>", table_cell_bold),
            Paragraph(
                "• <b>Especificación de Requisitos (ERS):</b> Catálogo estructurado de 30 Requisitos Funcionales (RF-001 al RF-030) y 18 Requisitos No Funcionales (RNF-001 al RNF-018) bajo IEEE 830.<br/>"
                "• <b>Diagrama de Casos de Uso:</b> Actores (Administrador, Cajero, Oficial de Crédito, Cliente) y Casos de Uso bancarios con dependencias <i>&lt;&lt;include&gt;&gt;</i> y <i>&lt;&lt;extend&gt;&gt;</i>.<br/>"
                "• <b>Modelo de Dominio:</b> Diagrama de clases conceptuales (Banco, Usuario, Cliente, Cuenta, Depósito, Retiro, Préstamo, Cuota, Bitácora).<br/>"
                "• <b>Diagrama de Actividad:</b> Flujo del proceso de transacciones en ventanilla con carriles (Swimlanes).<br/>"
                "• <b>Diagramas de Secuencia:</b> Flujos clave implementados: 1) Depósito con bloqueo pesimista ACID; 2) Retiro con autenticación biométrica WebAuthn; 3) Préstamo y amortización.",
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
    # SECCIÓN 1: ESPECIFICACIÓN DE REQUISITOS DE SOFTWARE (ERS)
    # =========================================================================
    story.append(Paragraph("1. Especificación de Requisitos de Software (ERS)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El presente apartado resume formalmente la <b>Especificación de Requisitos de Software (ERS)</b> desarrollada "
        "para el Sistema Bancario Modular de Alta Seguridad, estructurada bajo las recomendaciones del estándar internacional "
        "<b>IEEE Std 830-1998</b> e <b>ISO/IEC/IEEE 29148:2018</b>. El sistema abarca 30 Requisitos Funcionales (RF) "
        "distribuidos en 6 subsistemas y 18 Requisitos No Funcionales (RNF).",
        body_style
    ))

    # Tabla de Requisitos Funcionales (RF)
    story.append(Paragraph("Catálogo Estructurado de Requisitos Funcionales (RF-001 al RF-030):", h2_style))

    rf_data = [
        [
            Paragraph("<b>Módulo</b>", table_header),
            Paragraph("<b>Código</b>", table_header),
            Paragraph("<b>Nombre del Requisito</b>", table_header),
            Paragraph("<b>Descripción Funcional y Regla de Negocio</b>", table_header),
        ],
        [
            Paragraph("<b>M1. Identidad y Acceso (RBAC)</b>", table_cell_bold),
            Paragraph("RF-001<br/>RF-002<br/>RF-003", table_cell_bold),
            Paragraph("Gestión de Usuarios y Roles<br/>Autenticación y Sesión<br/>Aislamiento Multi-Tenant", table_cell),
            Paragraph("El sistema debe gestionar usuarios con roles estrictos (Admin, Cajero, Asesor, Cliente). Control de sesiones con tokens HTTP-only y aislamiento forzoso de datos entre Banco Unión y BMSC mediante <code>banco_id</code>.", table_cell),
        ],
        [
            Paragraph("<b>M2. Clientes y Cuentas (KYC)</b>", table_cell_bold),
            Paragraph("RF-004<br/>RF-005<br/>RF-006<br/>RF-007", table_cell_bold),
            Paragraph("Registro de Expediente KYC<br/>Apertura Cuentas Ahorro/Cte<br/>Generación Número Cuenta<br/>Asociación Biometría", table_cell),
            Paragraph("Registro de titulares con validación de carnet (CI). Apertura de Cuentas de Ahorro y Corrientes con código único de 10 dígitos. Registro de credenciales biométricas WebAuthn FIDO2 para operaciones seguras.", table_cell),
        ],
        [
            Paragraph("<b>M3. Operaciones Ventanilla</b>", table_cell_bold),
            Paragraph("RF-008<br/>RF-009<br/>RF-010<br/>RF-011", table_cell_bold),
            Paragraph("Depósitos en Efectivo<br/>Retiros de Fondos<br/>Validación Límite Diario<br/>Emisión de Comprobantes", table_cell),
            Paragraph("Recepción de abonos con bloqueo pesimista <code>lockForUpdate</code>. Retiros validados contra saldo disponible y límite diario institucional (Bs. 10,000/día). Generación inmediata de papeleta de caja digital e imprimible.", table_cell),
        ],
        [
            Paragraph("<b>M4. Créditos y Préstamos</b>", table_cell_bold),
            Paragraph("RF-012<br/>RF-013<br/>RF-014<br/>RF-015", table_cell_bold),
            Paragraph("Simulador de Créditos<br/>Evaluación Capacidad Endeudamiento<br/>Aprobación y Desembolso<br/>Cobro y Amortización", table_cell),
            Paragraph("Cálculo de cronogramas bajo Sistema Francés (cuota fija) y Alemán (cuota decreciente). Validación de capacidad de endeudamiento máxima del 40% del ingreso mensual. Desembolso automático en cuenta asociada.", table_cell),
        ],
        [
            Paragraph("<b>M5. Banca Digital y Transferencias</b>", table_cell_bold),
            Paragraph("RF-016<br/>RF-017<br/>RF-018", table_cell_bold),
            Paragraph("Consulta Saldo Consolidado<br/>Transferencias Propias/Terceros<br/>Validación Titular Destino", table_cell),
            Paragraph("Visualización reactiva en tiempo real del extracto bancario. Transferencias atómicas entre cuentas del mismo banco o interbancarias, verificando la identidad del titular receptor antes de confirmar el débito.", table_cell),
        ],
        [
            Paragraph("<b>M6. Seguridad y Auditoría</b>", table_cell_bold),
            Paragraph("RF-019<br/>...<br/>RF-030", table_cell_bold),
            Paragraph("Bitácora Transaccional Inmutable<br/>Cierre y Arqueo de Caja<br/>Reportes Financieros", table_cell),
            Paragraph("Registro forense inmutable de toda transacción: IP, marca temporal, usuario operador, cuenta afectada, monto y código hash. Arqueo y conciliación contable de fin de jornada por cajero.", table_cell),
        ],
    ]
    rf_table = Table(rf_data, colWidths=[95, 45, 120, 244])
    rf_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(rf_table)
    story.append(Spacer(1, 8))

    # Tabla de Requisitos No Funcionales (RNF)
    story.append(Paragraph("Catálogo de Requisitos No Funcionales Críticos (RNF):", h2_style))

    rnf_data = [
        [
            Paragraph("<b>Código</b>", table_header),
            Paragraph("<b>Atributo de Calidad</b>", table_header),
            Paragraph("<b>Criterio de Aceptación y Métrica Verificable</b>", table_header),
            Paragraph("<b>Implementación Técnica en el Sistema</b>", table_header),
        ],
        [
            Paragraph("<b>RNF-001</b>", table_cell_bold),
            Paragraph("Seguridad Criptográfica", table_cell),
            Paragraph("Las contraseñas de usuarios deben protegerse mediante algoritmos unidireccionales robustos con factor de costo.", table_cell),
            Paragraph("Hash Bcrypt (12 rondas) y autenticación multifactor WebAuthn FIDO2 con claves públicas criptográficas.", table_cell),
        ],
        [
            Paragraph("<b>RNF-003</b>", table_cell_bold),
            Paragraph("Transaccionalidad ACID", table_cell),
            Paragraph("Toda transacción financiera incompleta debe revertirse al 100% sin dejar saldos inconsistentes.", table_cell),
            Paragraph("Uso de <code>DB::transaction()</code> con rollback automático ante excepciones en PostgreSQL.", table_cell),
        ],
        [
            Paragraph("<b>RNF-007</b>", table_cell_bold),
            Paragraph("Concurrencia Financiera", table_cell),
            Paragraph("El sistema debe impedir el doble gasto y colisiones ante transacciones simultáneas sobre la misma cuenta.", table_cell),
            Paragraph("Bloqueo pesimista a nivel de fila <code>lockForUpdate()</code> en las sentencias de débito y crédito.", table_cell),
        ],
        [
            Paragraph("<b>RNF-010</b>", table_cell_bold),
            Paragraph("Rendimiento y Latencia", table_cell),
            Paragraph("El 95% de las peticiones transaccionales deben responder en un tiempo inferior a 1,000 ms.", table_cell),
            Paragraph("Arquitectura Inertia.js v2 sin overhead de APIs REST desacopladas y consultas indexadas por <code>numero_cuenta</code>.", table_cell),
        ],
        [
            Paragraph("<b>RNF-013</b>", table_cell_bold),
            Paragraph("Auditabilidad Forense", table_cell),
            Paragraph("Toda operación de modificación de fondos debe quedar registrada de forma inalterable.", table_cell),
            Paragraph("Tabla <code>bitacora_transacciones</code> con triggers y auditoría de usuario, IP y estado previo.", table_cell),
        ],
    ]
    rnf_table = Table(rnf_data, colWidths=[55, 105, 174, 170])
    rnf_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(rnf_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 2: DIAGRAMA DE CASOS DE USO (UML)
    # =========================================================================
    story.append(Paragraph("2. Diagrama de Casos de Uso del Sistema Bancario (UML)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El modelo de Casos de Uso captura los requisitos funcionales desde la perspectiva de los actores que interactúan "
        "con el sistema. A continuación se presentan los actores del dominio y la matriz formal de Casos de Uso con sus "
        "relaciones de dependencia (<b>&lt;&lt;include&gt;&gt;</b> y <b>&lt;&lt;extend&gt;&gt;</b>).",
        body_style
    ))

    # Matriz de Casos de Uso por Actor
    cu_data = [
        [
            Paragraph("<b>Actor UML</b>", table_header),
            Paragraph("<b>Casos de Uso Principales</b>", table_header),
            Paragraph("<b>Relaciones &lt;&lt;include&gt;&gt;</b>", table_header),
            Paragraph("<b>Relaciones &lt;&lt;extend&gt;&gt;</b>", table_header),
        ],
        [
            Paragraph("<b>Cajero de Ventanilla</b><br/>(Operador Financiero)", table_cell_bold),
            Paragraph(
                "• <b>CU-01:</b> Registrar Depósito en Efectivo<br/>"
                "• <b>CU-02:</b> Procesar Retiro de Fondos<br/>"
                "• <b>CU-03:</b> Consultar Saldo en Ventanilla<br/>"
                "• <b>CU-04:</b> Efectuar Cierre de Caja Diario",
                table_cell
            ),
            Paragraph(
                "• &lt;&lt;include&gt;&gt; <i>Verificar Estado Cuenta Activa</i><br/>"
                "• &lt;&lt;include&gt;&gt; <i>Autenticar Operador Cajero</i><br/>"
                "• &lt;&lt;include&gt;&gt; <i>Bloqueo Pesimista ACID</i>",
                table_cell
            ),
            Paragraph(
                "• &lt;&lt;extend&gt;&gt; <i>Imprimir Papeleta Comprobante</i><br/>"
                "• &lt;&lt;extend&gt;&gt; <i>Alerta por Saldo Insuficiente</i><br/>"
                "• &lt;&lt;extend&gt;&gt; <i>Alerta Límite Diario Superado</i>",
                table_cell
            ),
        ],
        [
            Paragraph("<b>Oficial de Crédito</b><br/>(Asesor Financiero)", table_cell_bold),
            Paragraph(
                "• <b>CU-05:</b> Registrar Solicitud de Préstamo<br/>"
                "• <b>CU-06:</b> Simular Cuotas (Francés / Alemán)<br/>"
                "• <b>CU-07:</b> Evaluar Capacidad de Pago<br/>"
                "• <b>CU-08:</b> Aprobar y Desembolsar Crédito",
                table_cell
            ),
            Paragraph(
                "• &lt;&lt;include&gt;&gt; <i>Validar KYC del Solicitante</i><br/>"
                "• &lt;&lt;include&gt;&gt; <i>Generar Cronograma Cuotas</i><br/>"
                "• &lt;&lt;include&gt;&gt; <i>Acreditar Fondos en Cuenta</i>",
                table_cell
            ),
            Paragraph(
                "• &lt;&lt;extend&gt;&gt; <i>Rechazo por Capacidad &gt; 40%</i><br/>"
                "• &lt;&lt;extend&gt;&gt; <i>Exoneración Especial por Garante</i>",
                table_cell
            ),
        ],
        [
            Paragraph("<b>Cliente / Usuario Digital</b><br/>(Banca Web)", table_cell_bold),
            Paragraph(
                "• <b>CU-09:</b> Iniciar Sesión con Biometría WebAuthn<br/>"
                "• <b>CU-10:</b> Consultar Posición Consolidada<br/>"
                "• <b>CU-11:</b> Ejecutar Transferencia a Terceros<br/>"
                "• <b>CU-12:</b> Descargar Extracto Bancario PDF",
                table_cell
            ),
            Paragraph(
                "• &lt;&lt;include&gt;&gt; <i>Validar Token FIDO2 / PIN</i><br/>"
                "• &lt;&lt;include&gt;&gt; <i>Comprobar Saldo Disponible</i><br/>"
                "• &lt;&lt;include&gt;&gt; <i>Verificar Identidad Receptor</i>",
                table_cell
            ),
            Paragraph(
                "• &lt;&lt;extend&gt;&gt; <i>Notificación SMS / Email</i><br/>"
                "• &lt;&lt;extend&gt;&gt; <i>Registro de Cuenta Frecuente</i>",
                table_cell
            ),
        ],
        [
            Paragraph("<b>Administrador del Sistema</b><br/>(Gobierno de TI)", table_cell_bold),
            Paragraph(
                "• <b>CU-13:</b> Administrar Usuarios y Permisos RBAC<br/>"
                "• <b>CU-14:</b> Gestionar Parámetros de Tenant Bancario<br/>"
                "• <b>CU-15:</b> Auditar Registro Forense de Operaciones<br/>"
                "• <b>CU-16:</b> Generar Balance Consolidado Institucional",
                table_cell
            ),
            Paragraph(
                "• &lt;&lt;include&gt;&gt; <i>Autenticación de Dos Factores 2FA</i><br/>"
                "• &lt;&lt;include&gt;&gt; <i>Filtro por Banco (Tenant Scope)</i>",
                table_cell
            ),
            Paragraph(
                "• &lt;&lt;extend&gt;&gt; <i>Bloqueo Preventivo de Cuenta</i><br/>"
                "• &lt;&lt;extend&gt;&gt; <i>Exportación Forense CSV/PDF</i>",
                table_cell
            ),
        ],
    ]
    cu_table = Table(cu_data, colWidths=[105, 145, 125, 129])
    cu_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(cu_table)
    story.append(Spacer(1, 8))

    # Especificación Detallada de Caso de Uso Representativo
    story.append(Paragraph("Especificación Formal de Caso de Uso Crítico: CU-02 (Procesar Retiro de Fondos)", h2_style))

    cu_detalle_data = [
        [Paragraph("<b>Identificador:</b>", meta_style), Paragraph("<b>CU-02: Procesar Retiro de Fondos en Ventanilla con Biometría</b>", meta_style)],
        [Paragraph("<b>Actor Principal:</b>", meta_style), Paragraph("Cajero de Ventanilla (en presencia del Cliente titular)", meta_style)],
        [Paragraph("<b>Precondición:</b>", meta_style), Paragraph("El cajero tiene su caja abierta; la cuenta del cliente existe y está en estado <code>ACTIVA</code>.", meta_style)],
        [Paragraph("<b>Flujo Principal:</b>", meta_style), Paragraph(
            "1. El cajero ingresa el número de cuenta o carnet (CI) del cliente.<br/>"
            "2. El sistema recupera el expediente y solicita autenticación biométrica.<br/>"
            "3. El cliente coloca su huella en el lector WebAuthn FIDO2; el sistema valida la firma pública.<br/>"
            "4. El cajero ingresa el monto a retirar (ej. Bs. 500.00).<br/>"
            "5. El sistema verifica que: <i>Monto &le; Saldo Disponible</i> y <i>(RetirosHoy + Monto) &le; LímiteDiario</i>.<br/>"
            "6. El sistema inicia transacción <code>DB::transaction()</code> con bloqueo pesimista <code>lockForUpdate</code>.<br/>"
            "7. Se debita el saldo, se inserta registro en tabla <code>retiros</code> y en <code>bitacora_transacciones</code>.<br/>"
            "8. El sistema confirma la operación y emite el comprobante para entrega del efectivo.",
            table_cell
        )],
        [Paragraph("<b>Flujos Alternativos:</b>", meta_style), Paragraph(
            "• <b>5a. Saldo Insuficiente:</b> El sistema cancela la operación y muestra: <i>'Fondos insuficientes en cuenta'</i>.<br/>"
            "• <b>5b. Límite Diario Excedido:</b> Se notifica que supera el cupo de Bs. 10,000/día y se rechaza.<br/>"
            "• <b>3a. Fallo Biométrico:</b> Se deniega el retiro y se registra intento fallido en auditoría.",
            table_cell
        )],
        [Paragraph("<b>Postcondición:</b>", meta_style), Paragraph("El saldo disponible disminuye exactamente en el monto retirado; el efectivo se entrega y queda bitácora inmutable.", meta_style)],
    ]
    cu_detalle_table = Table(cu_detalle_data, colWidths=[110, 394])
    cu_detalle_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(cu_detalle_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 3: MODELO DE DOMINIO (DOMAIN MODEL UML)
    # =========================================================================
    story.append(Paragraph("3. Modelo de Dominio del Sistema Bancario (Domain Model UML)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El <b>Modelo de Dominio</b> representa las clases conceptuales del negocio financiero, sus atributos esenciales, "
        "las relaciones semánticas (Asociación, Agregación, Composición) y las reglas de multiplicidad. Refleja fielmente "
        "el esquema relacional implementado en PostgreSQL 16 bajo la arquitectura Multi-Tenant.",
        body_style
    ))

    # Tabla de Clases del Dominio
    clases_data = [
        [
            Paragraph("<b>Clase Conceptual</b>", table_header),
            Paragraph("<b>Atributos Principales del Negocio</b>", table_header),
            Paragraph("<b>Relación y Multiplicidad</b>", table_header),
            Paragraph("<b>Semántica y Rol en el Sistema</b>", table_header),
        ],
        [
            Paragraph("<b>Banco<br/>(Tenant)</b>", table_cell_bold),
            Paragraph("• id: BigInt<br/>• codigo: String(10)<br/>• razon_social: String<br/>• estado: Boolean", table_cell),
            Paragraph("<b>1</b> agrupa a <b>1..*</b> Sucursales<br/><b>1</b> aísla a <b>1..*</b> Cuentas<br/><b>1</b> gobierna <b>1..*</b> Usuarios", table_cell),
            Paragraph("Raíz de multi-tenancy. Cada registro del sistema pertenece exclusivamente a un banco (Banco Unión o BMSC).", table_cell),
        ],
        [
            Paragraph("<b>Cliente<br/>(Titular KYC)</b>", table_cell_bold),
            Paragraph("• id: BigInt<br/>• ci: String(15)<br/>• nombres, apellidos<br/>• ingreso_mensual: Decimal<br/>• public_key_fido2: Text", table_cell),
            Paragraph("<b>1</b> posee <b>1..*</b> Cuentas<br/><b>1</b> solicita <b>0..*</b> Préstamos<br/><b>1</b> asociado a <b>1..1</b> Usuario", table_cell),
            Paragraph("Expediente del cliente bancario con credencial biométrica WebAuthn y evaluación crediticia.", table_cell),
        ],
        [
            Paragraph("<b>Cuenta<br/>(Producto Financiero)</b>", table_cell_bold),
            Paragraph("• id: BigInt<br/>• numero_cuenta: String(10)<br/>• tipo: Ahorro | Corriente<br/>• saldo_disponible: Decimal<br/>• estado: Activa | Bloqueada", table_cell),
            Paragraph("<b>1</b> registra <b>0..*</b> Depósitos<br/><b>1</b> registra <b>0..*</b> Retiros<br/><b>1</b> origen de <b>0..*</b> Transferencias", table_cell),
            Paragraph("Núcleo de fondos del cliente. Protegida contra sobregiros y bloqueada pesimistamente en transacciones concurrentes.", table_cell),
        ],
        [
            Paragraph("<b>Transaccion<br/>(Depósito / Retiro)</b>", table_cell_bold),
            Paragraph("• id: BigInt<br/>• tipo: Deposito | Retiro<br/>• monto: Decimal(12,2)<br/>• saldo_anterior, saldo_posterior<br/>• fecha_hora: Timestamp", table_cell),
            Paragraph("<b>1..*</b> pertenecen a <b>1</b> Cuenta<br/><b>1..*</b> procesadas por <b>1</b> Cajero<br/><b>1</b> genera <b>1</b> Comprobante", table_cell),
            Paragraph("Movimiento de fondos atómico e inmutable. Registra trazabilidad contable de saldos antes y después del impacto.", table_cell),
        ],
        [
            Paragraph("<b>Prestamo<br/>(Operación Crédito)</b>", table_cell_bold),
            Paragraph("• id: BigInt<br/>• monto_aprobado: Decimal<br/>• tasa_nominal_anual: Decimal<br/>• plazo_meses: Integer<br/>• sistema: Frances | Aleman<br/>• estado: Vigente | Pagado", table_cell),
            Paragraph("<b>1</b> compuesto por <b>1..*</b> Cuotas<br/><b>1</b> desembolsado en <b>1</b> Cuenta<br/><b>1</b> gestionado por <b>1</b> Asesor", table_cell),
            Paragraph("Operación crediticia sujeta al límite de endeudamiento (&le; 40%). Genera tabla de amortización con cuotas fijas o decrecientes.", table_cell),
        ],
        [
            Paragraph("<b>CuotaAmortizacion<br/>(Detalle Plan Pago)</b>", table_cell_bold),
            Paragraph("• id: BigInt<br/>• numero_cuota: Integer<br/>• capital, interes: Decimal<br/>• cuota_total: Decimal<br/>• fecha_vencimiento: Date<br/>• estado: Pendiente | Pagada", table_cell),
            Paragraph("<b>1..*</b> componen exactamente a <b>1</b> Préstamo", table_cell),
            Paragraph("Desglose cronológico de cada pago mensual. Actualiza el saldo capital del préstamo cuando se abona.", table_cell),
        ],
        [
            Paragraph("<b>BitacoraTransaccion<br/>(Auditoría Forense)</b>", table_cell_bold),
            Paragraph("• id: BigInt<br/>• usuario_id, accion: String<br/>• tabla_afectada, registro_id<br/>• ip_origen, payload: Jsonb<br/>• hash_verificacion: String", table_cell),
            Paragraph("<b>1..*</b> registran acciones de <b>1</b> Usuario<br/><b>1..*</b> auditan cambios en <b>1..*</b> Tablas", table_cell),
            Paragraph("Registro forense inmutable de alta seguridad (requisito normativo ASFI para auditorías financieras).", table_cell),
        ],
    ]
    clases_table = Table(clases_data, colWidths=[90, 140, 134, 140])
    clases_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(clases_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 4: DIAGRAMA DE ACTIVIDAD (UML)
    # =========================================================================
    story.append(Paragraph("4. Diagrama de Actividad — Flujo Transaccional en Ventanilla (UML)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El <b>Diagrama de Actividad</b> modela el comportamiento dinámico y la lógica de control del proceso transaccional "
        "más crítico del banco (Depósitos y Retiros en Ventanilla). Utiliza <b>carriles de responsabilidad (Swimlanes)</b> "
        "para ilustrar la interacción concurrente entre el Cliente, el Cajero y el Servidor Central.",
        body_style
    ))

    # Estructura del Diagrama de Actividad con Swimlanes
    actividad_data = [
        [
            Paragraph("<b>Paso</b>", table_header),
            Paragraph("<b>Carril: Cliente</b>", table_header),
            Paragraph("<b>Carril: Cajero de Ventanilla</b>", table_header),
            Paragraph("<b>Carril: Sistema Central (Backend Laravel + PostgreSQL)</b>", table_header),
        ],
        [
            Paragraph("<b>1. Inicio</b>", table_cell_bold),
            Paragraph("Se presenta en ventanilla y solicita depósito o retiro de fondos.", table_cell),
            Paragraph("Solicita carnet (CI) o número de cuenta bancaria.", table_cell),
            Paragraph("Espera recepción de petición de búsqueda de cliente.", table_cell),
        ],
        [
            Paragraph("<b>2. Consulta</b>", table_cell_bold),
            Paragraph("—", table_cell),
            Paragraph("Digita CI o número de cuenta en la interfaz Vue 3.", table_cell),
            Paragraph("Consulta tabla <code>cuentas</code> con filtro Multi-Tenant (<code>banco_id</code>). Retorna datos del titular y estado.", table_cell),
        ],
        [
            Paragraph("<b>3. Decisión:<br/>¿Cuenta Activa?</b>", table_cell_bold),
            Paragraph("—", table_cell),
            Paragraph("Si está bloqueada: informa al cliente y finaliza operación.", table_cell),
            Paragraph("<b>Nodo de Decisión:</b> [Si es inactiva] &rarr; Notifica error.<br/>[Si es activa] &rarr; Habilita panel transaccional.", table_cell),
        ],
        [
            Paragraph("<b>4. Biometría<br/>(Si es Retiro)</b>", table_cell_bold),
            Paragraph("Coloca dedo en sensor WebAuthn FIDO2 en la ventanilla.", table_cell),
            Paragraph("Monitorea modal de autenticación biométrica.", table_cell),
            Paragraph("Valida firma criptográfica con la clave pública guardada en <code>clientes.public_key_fido2</code>.", table_cell),
        ],
        [
            Paragraph("<b>5. Decisión:<br/>¿Fondos OK?</b>", table_cell_bold),
            Paragraph("—", table_cell),
            Paragraph("Ingresa monto de la transacción y confirma solicitud.", table_cell),
            Paragraph("<b>Nodo de Decisión:</b><br/>• ¿Monto &le; Saldo disponible?<br/>• ¿Retiros acumulados del día &le; Bs. 10,000?<br/>[No] &rarr; Cancela con código HTTP 422.<br/>[Sí] &rarr; Procede al bloqueo transaccional.", table_cell),
        ],
        [
            Paragraph("<b>6. Ejecución ACID<br/>(Fork / Join)</b>", table_cell_bold),
            Paragraph("—", table_cell),
            Paragraph("La pantalla muestra indicador de procesamiento en curso.", table_cell),
            Paragraph("<b>Bifurcación Atómica:</b><br/>1. <code>Cuenta::where('id', $id)->lockForUpdate()</code>.<br/>2. Modifica <code>saldo_disponible</code> (+ abono / - cargo).<br/>3. Inserta registro en <code>depositos</code> o <code>retiros</code>.<br/>4. Inserta auditoría en <code>bitacora_transacciones</code>.<br/><b>Join:</b> Confirma con <code>DB::commit()</code>.", table_cell),
        ],
        [
            Paragraph("<b>7. Fin</b>", table_cell_bold),
            Paragraph("Recibe efectivo (si retiro) y papeleta sellada.", table_cell),
            Paragraph("Entrega/recibe dinero físico e imprime comprobante.", table_cell),
            Paragraph("Genera comprobante con código hash de seguridad y actualiza vista en milisegundos.", table_cell),
        ],
    ]
    actividad_table = Table(actividad_data, colWidths=[65, 110, 130, 199])
    actividad_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(actividad_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 5: DIAGRAMAS DE SECUENCIA DE FLUJOS CLAVE (UML)
    # =========================================================================
    story.append(Paragraph("5. Diagramas de Secuencia de Flujos Clave (UML)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Los <b>Diagramas de Secuencia UML</b> modelan el intercambio cronológico de mensajes entre objetos y controladores "
        "para los tres flujos neurálgicos del sistema bancario, ilustrando cómo el backend Laravel y PostgreSQL "
        "garantizan consistencia contable, no-repudio biométrico y mitigación de concurrencia.",
        body_style
    ))

    # Flujo Clave 1: Depósito en Ventanilla
    story.append(Paragraph("Flujo Clave 1: Depósito en Ventanilla con Bloqueo Pesimista ACID (lockForUpdate)", h2_style))
    story.append(Paragraph(
        "<b>Participantes:</b> <code>Cajero (Actor)</code> &rarr; <code>Vue UI (Boundary)</code> &rarr; <code>DepositoController (Control)</code> &rarr; <code>DB::transaction (Entity)</code> &rarr; <code>Cuenta (Model)</code> &rarr; <code>Deposito (Model)</code> &rarr; <code>Bitacora (Service)</code>",
        body_style
    ))

    secuencia1_data = [
        [
            Paragraph("<b>Paso</b>", table_header),
            Paragraph("<b>Objeto Emisor</b>", table_header),
            Paragraph("<b>Objeto Receptor</b>", table_header),
            Paragraph("<b>Mensaje / Invocación de Método</b>", table_header),
            Paragraph("<b>Propósito y Garantía Técnica</b>", table_header),
        ],
        [
            Paragraph("1", table_cell_bold),
            Paragraph("Cajero", table_cell),
            Paragraph("Vue UI (Inertia)", table_cell),
            Paragraph("<code>submitForm(cuenta_id, monto, glosa)</code>", code_style),
            Paragraph("Envía datos del depósito desde el formulario reactivo.", table_cell),
        ],
        [
            Paragraph("2", table_cell_bold),
            Paragraph("Vue UI", table_cell),
            Paragraph("DepositoController", table_cell),
            Paragraph("<code>POST /depositos (HTTP JSON)</code>", code_style),
            Paragraph("Llamada al backend con protección contra ataques CSRF.", table_cell),
        ],
        [
            Paragraph("3", table_cell_bold),
            Paragraph("DepositoController", table_cell),
            Paragraph("DB (PostgreSQL)", table_cell),
            Paragraph("<code>DB::beginTransaction()</code>", code_style),
            Paragraph("Abre frontera transaccional atómica.", table_cell),
        ],
        [
            Paragraph("4", table_cell_bold),
            Paragraph("DepositoController", table_cell),
            Paragraph("Cuenta (Eloquent)", table_cell),
            Paragraph("<code>Cuenta::where('id', $id)->lockForUpdate()->first()</code>", code_style),
            Paragraph("<b>Bloqueo Pesimista (ACID):</b> Impide lecturas sucias y carreras con retiros concurrentes.", table_cell),
        ],
        [
            Paragraph("5", table_cell_bold),
            Paragraph("DepositoController", table_cell),
            Paragraph("Cuenta (Eloquent)", table_cell),
            Paragraph("<code>$cuenta->increment('saldo_disponible', $monto)</code>", code_style),
            Paragraph("Actualiza el balance contable de la cuenta.", table_cell),
        ],
        [
            Paragraph("6", table_cell_bold),
            Paragraph("DepositoController", table_cell),
            Paragraph("Deposito (Eloquent)", table_cell),
            Paragraph("<code>Deposito::create(['saldo_posterior' => $nuevoSaldo, ...])</code>", code_style),
            Paragraph("Crea el asiento contable inmutable del abono.", table_cell),
        ],
        [
            Paragraph("7", table_cell_bold),
            Paragraph("DepositoController", table_cell),
            Paragraph("Bitacora (Auditoría)", table_cell),
            Paragraph("<code>Bitacora::registrar('DEPOSITO_VENTANILLA', $info)</code>", code_style),
            Paragraph("Registra auditoría con usuario, fecha, hora e IP.", table_cell),
        ],
        [
            Paragraph("8", table_cell_bold),
            Paragraph("DepositoController", table_cell),
            Paragraph("DB (PostgreSQL)", table_cell),
            Paragraph("<code>DB::commit()</code>", code_style),
            Paragraph("Consolida los cambios en disco y libera el lock.", table_cell),
        ],
        [
            Paragraph("9", table_cell_bold),
            Paragraph("DepositoController", table_cell),
            Paragraph("Vue UI", table_cell),
            Paragraph("<code>HTTP 200 OK (Comprobante JSON)</code>", code_style),
            Paragraph("Retorna confirmación y abre modal de papeleta.", table_cell),
        ],
    ]
    sec1_table = Table(secuencia1_data, colWidths=[25, 95, 100, 164, 120])
    sec1_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(sec1_table)
    story.append(Spacer(1, 8))

    # Flujo Clave 2: Retiro con Biometría WebAuthn
    story.append(Paragraph("Flujo Clave 2: Retiro de Fondos con Autenticación Biométrica WebAuthn FIDO2", h2_style))

    secuencia2_data = [
        [
            Paragraph("<b>Paso</b>", table_header),
            Paragraph("<b>Objeto Emisor</b>", table_header),
            Paragraph("<b>Objeto Receptor</b>", table_header),
            Paragraph("<b>Mensaje / Invocación de Método</b>", table_header),
            Paragraph("<b>Propósito y Garantía Técnica</b>", table_header),
        ],
        [
            Paragraph("1", table_cell_bold),
            Paragraph("Cliente", table_cell),
            Paragraph("Lector Biométrico", table_cell),
            Paragraph("<code>CapturaHuellaDactilar()</code>", code_style),
            Paragraph("Cliente coloca dedo en el sensor físico.", table_cell),
        ],
        [
            Paragraph("2", table_cell_bold),
            Paragraph("Navegador Web", table_cell),
            Paragraph("navigator.credentials", table_cell),
            Paragraph("<code>navigator.credentials.get({publicKey: challenge})</code>", code_style),
            Paragraph("Estándar <b>WebAuthn FIDO2</b> genera firma criptográfica.", table_cell),
        ],
        [
            Paragraph("3", table_cell_bold),
            Paragraph("Vue UI", table_cell),
            Paragraph("RetiroController", table_cell),
            Paragraph("<code>POST /retiros (monto, biometria_assertion)</code>", code_style),
            Paragraph("Envía aserción biométrica firmada al backend.", table_cell),
        ],
        [
            Paragraph("4", table_cell_bold),
            Paragraph("RetiroController", table_cell),
            Paragraph("WebAuthnService", table_cell),
            Paragraph("<code>verifyAssertion($assertion, $cliente->public_key)</code>", code_style),
            Paragraph("Verifica firma con clave pública. No viaja huella en red.", table_cell),
        ],
        [
            Paragraph("5", table_cell_bold),
            Paragraph("RetiroController", table_cell),
            Paragraph("Cuenta (Eloquent)", table_cell),
            Paragraph("<code>validarLimiteDiario($monto) && validarSaldo($monto)</code>", code_style),
            Paragraph("Verifica que no exceda Bs. 10,000/día y tenga fondos.", table_cell),
        ],
        [
            Paragraph("6", table_cell_bold),
            Paragraph("RetiroController", table_cell),
            Paragraph("Cuenta (Eloquent)", table_cell),
            Paragraph("<code>$cuenta->decrement('saldo_disponible', $monto)</code>", code_style),
            Paragraph("Ejecución bajo <code>lockForUpdate</code> y deducción del saldo.", table_cell),
        ],
        [
            Paragraph("7", table_cell_bold),
            Paragraph("RetiroController", table_cell),
            Paragraph("Retiro (Eloquent)", table_cell),
            Paragraph("<code>Retiro::create(['autorizado_biometria' => true, ...])</code>", code_style),
            Paragraph("Guarda comprobante con flag de no-repudio biométrico.", table_cell),
        ],
    ]
    sec2_table = Table(secuencia2_data, colWidths=[25, 95, 100, 164, 120])
    sec2_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(sec2_table)

    story.append(PageBreak())

    # Flujo Clave 3: Préstamos y Amortización
    story.append(Paragraph("Flujo Clave 3: Solicitud, Evaluación de Endeudamiento y Desembolso de Préstamo", h2_style))

    secuencia3_data = [
        [
            Paragraph("<b>Paso</b>", table_header),
            Paragraph("<b>Objeto Emisor</b>", table_header),
            Paragraph("<b>Objeto Receptor</b>", table_header),
            Paragraph("<b>Mensaje / Invocación de Método</b>", table_header),
            Paragraph("<b>Propósito y Garantía Técnica</b>", table_header),
        ],
        [
            Paragraph("1", table_cell_bold),
            Paragraph("Oficial Crédito", table_cell),
            Paragraph("Vue UI (Simulador)", table_cell),
            Paragraph("<code>simular(monto, plazo, tasa, sistema)</code>", code_style),
            Paragraph("Ingresa variables financieras solicitadas.", table_cell),
        ],
        [
            Paragraph("2", table_cell_bold),
            Paragraph("Vue UI", table_cell),
            Paragraph("PrestamoController", table_cell),
            Paragraph("<code>POST /prestamos/simular</code>", code_style),
            Paragraph("Envía parámetros para cálculo de amortización.", table_cell),
        ],
        [
            Paragraph("3", table_cell_bold),
            Paragraph("PrestamoController", table_cell),
            Paragraph("AmortizacionService", table_cell),
            Paragraph("<code>calcularTablaFrancesa($monto, $tasa, $plazo)</code>", code_style),
            Paragraph("Aplica fórmula de cuota fija: <i>C = P * [i(1+i)^n] / [(1+i)^n - 1]</i>.", table_cell),
        ],
        [
            Paragraph("4", table_cell_bold),
            Paragraph("PrestamoController", table_cell),
            Paragraph("EvaluadorCapacidad", table_cell),
            Paragraph("<code>evaluarRatioEndeudamiento($cuota, $cliente->ingreso)</code>", code_style),
            Paragraph("<b>Regla de Riesgo:</b> Verifica que <i>Cuota / Ingreso &le; 40%</i>.", table_cell),
        ],
        [
            Paragraph("5", table_cell_bold),
            Paragraph("PrestamoController", table_cell),
            Paragraph("Prestamo (Model)", table_cell),
            Paragraph("<code>Prestamo::create(['estado' => 'Aprobado', ...])</code>", code_style),
            Paragraph("Registra el préstamo y sus cuotas en base de datos.", table_cell),
        ],
        [
            Paragraph("6", table_cell_bold),
            Paragraph("PrestamoController", table_cell),
            Paragraph("Cuenta (Model)", table_cell),
            Paragraph("<code>$cuenta->increment('saldo_disponible', $montoAprobado)</code>", code_style),
            Paragraph("<b>Desembolso Atómico:</b> Acredita fondos inmediatamente en cuenta.", table_cell),
        ],
    ]
    sec3_table = Table(secuencia3_data, colWidths=[25, 95, 100, 164, 120])
    sec3_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(sec3_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 6: MATRIZ DE TRAZABILIDAD INTEGRAL
    # =========================================================================
    story.append(Paragraph("6. Matriz de Trazabilidad de Ingeniería de Software", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "La matriz de trazabilidad garantiza que cada requisito especificado en la ERS cuente con su correspondiente Caso de Uso, "
        "entidad de persistencia, flujo de secuencia y prueba automatizada verificada:",
        body_style
    ))

    trazabilidad_data = [
        [
            Paragraph("<b>Requisito ERS</b>", table_header),
            Paragraph("<b>Caso de Uso UML</b>", table_header),
            Paragraph("<b>Clase de Dominio</b>", table_header),
            Paragraph("<b>Flujo de Secuencia</b>", table_header),
            Paragraph("<b>Prueba Automatizada (xUnit/PHPUnit)</b>", table_header),
        ],
        [
            Paragraph("<b>RF-008:</b> Depósito Ventanilla", table_cell_bold),
            Paragraph("CU-01: Registrar Depósito", table_cell),
            Paragraph("<code>Cuenta</code>, <code>Deposito</code>", table_cell),
            Paragraph("Flujo Clave 1 (lockForUpdate)", table_cell),
            Paragraph("<code>test_deposito_incrementa_saldo_y_crea_registro()</code>", code_style),
        ],
        [
            Paragraph("<b>RF-009:</b> Retiro con Biometría", table_cell_bold),
            Paragraph("CU-02: Procesar Retiro", table_cell),
            Paragraph("<code>Cuenta</code>, <code>Retiro</code>", table_cell),
            Paragraph("Flujo Clave 2 (WebAuthn)", table_cell),
            Paragraph("<code>test_retiro_con_saldo_suficiente_y_limite_diario()</code>", code_style),
        ],
        [
            Paragraph("<b>RF-010:</b> Prevención Sobregiro", table_cell_bold),
            Paragraph("CU-02 (Alt 5a): Saldo Insuf.", table_cell),
            Paragraph("<code>Cuenta</code>", table_cell),
            Paragraph("Excepción HTTP 422", table_cell),
            Paragraph("<code>test_retiro_rechazado_por_saldo_insuficiente()</code>", code_style),
        ],
        [
            Paragraph("<b>RF-012:</b> Simulador Préstamos", table_cell_bold),
            Paragraph("CU-06: Simular Cuotas", table_cell),
            Paragraph("<code>Prestamo</code>, <code>Cuota</code>", table_cell),
            Paragraph("Flujo Clave 3 (Francés)", table_cell),
            Paragraph("<code>test_simulador_prestamo_calculo_cuota_francesa()</code>", code_style),
        ],
        [
            Paragraph("<b>RF-013:</b> Capacidad Endeudamiento", table_cell_bold),
            Paragraph("CU-07: Evaluar Capacidad", table_cell),
            Paragraph("<code>Cliente</code>, <code>Prestamo</code>", table_cell),
            Paragraph("Filtro Ratio &le; 40%", table_cell),
            Paragraph("<code>test_prestamo_valida_capacidad_endeudamiento()</code>", code_style),
        ],
    ]
    traz_table = Table(trazabilidad_data, colWidths=[95, 95, 95, 95, 124])
    traz_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(traz_table)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF generado exitosamente: {filename}")

if __name__ == "__main__":
    target_path = "Documento_Requerimientos_y_Analisis_UML_Sistema_Bancario.pdf"
    build_pdf(target_path)
    
    # Rutas absolutas para copia segura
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
