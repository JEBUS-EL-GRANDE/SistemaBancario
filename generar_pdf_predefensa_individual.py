# -*- coding: utf-8 -*-
"""
Generador de Documento Académico PDF:
PRE-DEFENSA Y PRESENTACIÓN INDIVIDUAL DE HISTORIAS DE USUARIO
ESTUDIANTE: BENJAMÍN YUCRA
ROL: SCRUM MASTER + BACKEND DEVELOPER
Historias Asignadas: HU-005 (Depósitos), HU-006 (Retiros Biométricos), HU-008 (Préstamos)

Materia: Ingeniería de Software 1 - UAGRM FICH
Docente: Msc. Ing. Ligeron Rolando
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
        self.drawString(54, 752, "UAGRM FICH • INGENIERÍA DE SOFTWARE 1 — PRE-DEFENSA INDIVIDUAL")
        self.setFont("Helvetica", 8)
        self.drawRightString(558, 752, "BENJAMÍN YUCRA (SCRUM MASTER + BACKEND)")
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.6)
        self.line(54, 744, 558, 744)

        # Pie de página
        self.line(54, 45, 558, 45)
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748b"))
        self.drawString(54, 32, "Docente: Msc. Ing. Ligeron Rolando | Sistema Bancario Modular (HU-005, HU-006, HU-008)")
        page_text = f"Página {self._pageNumber} de {page_count}"
        self.drawRightString(558, 32, page_text)
        self.restoreState()

def build_pdf(filename="Predefensa_Individual_Benjamin_Yucra_Backend.pdf"):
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
    c_border = colors.HexColor("#e2e8f0")      # Slate 200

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
        fontSize=13.5,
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
        fontSize=11,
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

    code_box = ParagraphStyle(
        'CodeBox',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.2,
        leading=9.5,
        textColor=colors.HexColor("#0f172a"),
    )

    story = []

    # =========================================================================
    # PORTADA ACADÉMICA DE PRE-DEFENSA INDIVIDUAL
    # =========================================================================
    story.append(Paragraph("UNIVERSIDAD AUTÓNOMA GABRIEL RENÉ MORENO", ParagraphStyle(
        'UagrmHeader', fontName='Helvetica-Bold', fontSize=13, leading=16, textColor=c_blue
    )))
    story.append(Paragraph("FACULTAD INTEGRAL DEL CHACO (FICH) — CAMIRI", ParagraphStyle(
        'FichHeader', fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=c_muted
    )))
    story.append(Paragraph("Carrera de Ingeniería de Sistemas / Ingeniería Informática", ParagraphStyle(
        'CarreraHeader', fontName='Helvetica', fontSize=9, leading=12, textColor=c_muted
    )))
    story.append(Spacer(1, 10))

    banner_data = [[
        Paragraph("<font color='white'><b>DOCUMENTO DE PRE-DEFENSA Y EVALUACIÓN INDIVIDUAL (SCRUM)</b></font>", ParagraphStyle(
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
    story.append(Spacer(1, 12))

    story.append(Paragraph("DEFENSA INDIVIDUAL: NÚCLEO TRANSACCIONAL, SEGURIDAD BACKEND Y CRÉDITOS", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Sustentación de las Historias de Usuario HU-005, HU-006 y HU-008, Arquitectura en Laravel 12 y Aplicación de las 5 Actividades de Roger Pressman", subtitle_style))
    story.append(Spacer(1, 12))

    # Ficha del Estudiante y la Defensa
    info_data = [
        [Paragraph("<b>Estudiante / Defensor:</b>", meta_style), Paragraph("<b>BENJAMÍN YUCRA</b>", meta_style)],
        [Paragraph("<b>Rol Asignado en el Equipo:</b>", meta_style), Paragraph("<b>Scrum Master + Backend Developer</b>", meta_style)],
        [Paragraph("<b>Historias a Defender:</b>", meta_style), Paragraph("<b>HU-005</b> (Depósitos en Ventanilla)<br/><b>HU-006</b> (Retiros con Biometría WebAuthn)<br/><b>HU-008</b> (Préstamos y Amortización Francesa/Alemana)", meta_style)],
        [Paragraph("<b>Docente Evaluador:</b>", meta_style), Paragraph("<b>Msc. Ing. Ligeron Rolando</b>", meta_style)],
        [Paragraph("<b>Materia / Silabario:</b>", meta_style), Paragraph("Ingeniería de Software 1 (INF-312) • Gestión Académica 2026", meta_style)],
        [Paragraph("<b>Stack Tecnológico Backend:</b>", meta_style), Paragraph("PHP 8.2 • Laravel 12 • PostgreSQL 16 • Transacciones ACID • WebAuthn", meta_style)],
        [Paragraph("<b>Multi-Tenant Implementado:</b>", meta_style), Paragraph("Aislamiento de datos en tiempo real entre <b>Banco Unión</b> y <b>BMSC</b>", meta_style)],
        [Paragraph("<b>Estado de Implementación:</b>", meta_style), Paragraph("<font color='#047857'><b>100% Codificado, Probado con Seeders Demo y Funcionando</b></font>", meta_style)],
    ]
    info_table = Table(info_data, colWidths=[140, 364])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 12))

    resumen_data = [[
        Paragraph(
            "<b>Declaración del Defensor (Benjamín Yucra):</b><br/>"
            "<i>'Como Scrum Master y Responsable de Backend del proyecto, diseñé e implementé la lógica transaccional "
            "más sensible del sistema bancario: la gestión de depósitos inmediatos (HU-005), retiros blindados con "
            "bloqueo pesimista y biometría (HU-006), y el motor financiero de simulación y desembolso de préstamos (HU-008). "
            "A continuación defiendo el rigor matemático, la consistencia ACID y la arquitectura de software aplicada.'</i>",
            ParagraphStyle('DeclText', parent=body_style, fontSize=8, leading=11.5)
        )
    ]]
    resumen_table = Table(resumen_data, colWidths=[504])
    resumen_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#eff6ff")),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor("#3b82f6")),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(resumen_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 1: LAS 5 ACTIVIDADES DE PRESSMAN APLICADAS AL BACKEND
    # =========================================================================
    story.append(Paragraph("1. Aplicación de las 5 Actividades Estructurales de Roger Pressman", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "De acuerdo con el enfoque práctico de <b>Roger S. Pressman</b> (7ma Edición), el proceso de ingeniería de software "
        "para el núcleo backend transaccional se articuló en 5 actividades fundamentales:",
        body_style
    ))

    actividades_data = [
        [
            Paragraph("<b>Actividad de Pressman</b>", table_header),
            Paragraph("<b>Ejecución Específica en el Backend (Benjamín Yucra)</b>", table_header),
            Paragraph("<b>Entregable Técnico</b>", table_header),
        ],
        [
            Paragraph("<b>1. Comunicación</b>", table_cell_bold),
            Paragraph("Reuniones de levantamiento con el Product Owner (Carlos Ugarte) para entender la normativa ASFI sobre límites de retiro, fórmulas de amortización y trazabilidad.", table_cell),
            Paragraph("Historias de Usuario HU-005, HU-006 y HU-008 con Criterios de Aceptación.", table_cell),
        ],
        [
            Paragraph("<b>2. Planeación</b>", table_cell_bold),
            Paragraph("Estimación en Story Points (HU-005: 5 pts, HU-006: 8 pts, HU-008: 8 pts). Identificación de riesgos críticos: condición de carrera (Race Condition) y doble gasto.", table_cell),
            Paragraph("Sprint Backlog priorizado y matriz de mitigación de concurrencia.", table_cell),
        ],
        [
            Paragraph("<b>3. Modelado</b>", table_cell_bold),
            Paragraph("Diseño del modelo entidad-relación en PostgreSQL: tablas <code>depositos</code>, <code>retiros</code>, <code>prestamos</code>, <code>cuotas_amortizacion</code> y aislamiento multi-tenant <code>BelongsToBanco</code>.", table_cell),
            Paragraph("Diagrama relacional, restricciones CHECK y claves foráneas en cascada.", table_cell),
        ],
        [
            Paragraph("<b>4. Construcción</b>", table_cell_bold),
            Paragraph("Codificación en PHP 8.2 y Laravel 12. Implementación de transacciones atómicas (<code>DB::transaction</code>), bloqueo pesimista (<code>lockForUpdate()</code>) y validación WebAuthn.", table_cell),
            Paragraph("<code>DepositoController.php</code>, <code>RetiroController.php</code>, <code>PrestamoController.php</code>.", table_cell),
        ],
        [
            Paragraph("<b>5. Despliegue</b>", table_cell_bold),
            Paragraph("Ejecución de migraciones en PostgreSQL, poblado de datos reales con <code>DatosDemoSeeder.php</code> (mínimo 6 registros por banco) y compilación de endpoints con Inertia.js.", table_cell),
            Paragraph("Servidor local activo en <code>127.0.0.1:8000</code> y repositorio sincronizado en GitHub.", table_cell),
        ],
    ]
    actividades_table = Table(actividades_data, colWidths=[90, 280, 134])
    actividades_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(actividades_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 2: DEFENSA TÉCNICA DE HU-005 (DEPÓSITOS)
    # =========================================================================
    story.append(Paragraph("2. Defensa Técnica de HU-005: Procesamiento de Depósitos Bancarios", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    hu05_desc = [
        [
            Paragraph(
                "<b>Historia:</b> Como cajero bancario, quiero registrar depósitos en efectivo o cheque en las cuentas de los clientes, para acreditar los fondos inmediatamente garantizando la integridad contable y emitiendo un comprobante único.<br/>"
                "<b>Requisitos Silabario:</b> RF-009 (Depósito en efectivo), RF-010 (Depósito en cheque con retención), RF-012 (Acreditación inmediata), RF-013 (Comprobante).<br/>"
                "<b>Controlador Responsable:</b> <code>app/Http/Controllers/DepositoController.php</code> (Método: <code>store()</code>).",
                table_cell
            )
        ]
    ]
    hu05_table = Table(hu05_desc, colWidths=[504])
    hu05_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f1f5f9")),
        ('BOX', (0, 0), (-1, -1), 1, c_blue),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(hu05_table)
    story.append(Spacer(1, 6))

    story.append(Paragraph("Código Crítico y Lógica de Integridad ACID Implementada:", h2_style))
    code_deposito = (
        "DB::transaction(function () use ($validated, $request) {\n"
        "    // 1. Bloqueo pesimista a nivel de registro para evitar lecturas sucias\n"
        "    $cuenta = Cuenta::where('numero_cuenta', $validated['numero_cuenta'])->lockForUpdate()->firstOrFail();\n"
        "    if ($cuenta->estado !== 'activa') {\n"
        "        abort(422, 'No se puede depositar en una cuenta no activa.');\n"
        "    }\n"
        "    $monto = floatval($validated['monto']);\n"
        "    // 2. Acreditación de saldo contable y disponible (o retención si es cheque)\n"
        "    $saldoAnterior = $cuenta->saldo;\n"
        "    $cuenta->saldo += $monto;\n"
        "    $cuenta->saldo_contable += $monto;\n"
        "    $cuenta->save();\n"
        "    // 3. Generación de folio único y registro inmutable del depósito\n"
        "    $deposito = Deposito::create([... 'saldo_anterior' => $saldoAnterior, 'saldo_posterior' => $cuenta->saldo]);\n"
        "    // 4. Auditoría automática en la Bitácora\n"
        "    Bitacora::registrar('Depósito Bancario', ...);\n"
        "    return $deposito;\n"
        "});"
    )
    code_table = Table([[Paragraph(code_deposito.replace('\n', '<br/>').replace(' ', '&nbsp;'), code_box)]], colWidths=[504])
    code_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(code_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 3: DEFENSA TÉCNICA DE HU-006 (RETIROS BIOMÉTRICOS)
    # =========================================================================
    story.append(Paragraph("3. Defensa Técnica de HU-006: Retiros con Verificación Biométrica", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    hu06_desc = [
        [
            Paragraph(
                "<b>Historia:</b> Como cajero bancario, quiero procesar retiros de dinero mediante la verificación biométrica del cliente, para garantizar que las operaciones sean autorizadas por el titular legítimo, impidiendo el doble gasto.<br/>"
                "<b>Requisitos Silabario:</b> RF-014 (Retiro en ventanilla), RF-016 (Verificación biométrica WebAuthn), RF-017 (Validación de saldo), RF-018 (Control de límite diario).<br/>"
                "<b>Controlador Responsable:</b> <code>app/Http/Controllers/RetiroController.php</code> (Método: <code>store()</code>).",
                table_cell
            )
        ]
    ]
    hu06_table = Table(hu06_desc, colWidths=[504])
    hu06_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f1f5f9")),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor("#0284c7")),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(hu06_table)
    story.append(Spacer(1, 6))

    story.append(Paragraph("Blindaje Criptográfico y Prevención de Carrera (Race Condition):", h2_style))
    story.append(Paragraph(
        "<b>1. El Problema del Doble Gasto (Double Spending):</b> Si un cliente tiene Bs. 1,000 en su cuenta e intenta "
        "retirar Bs. 1,000 en ventanilla y al mismo tiempo transferir Bs. 1,000 por la web, sin bloqueo se leería el saldo "
        "concurrente y ambos débitos se procesarían, dejando un saldo ilegal de -Bs. 1,000.<br/>"
        "<b>2. Solución Aplicada:</b> Se implementó <code>lockForUpdate()</code> en PostgreSQL dentro de <code>DB::transaction()</code>. "
        "La segunda transacción queda en espera (bloqueo exclusivo de fila) hasta que la primera finalice. Al despertar, lee el saldo "
        "actualizado (Bs. 0) y el sistema aborta con error 422 <i>'Saldo insuficiente'</i>.<br/>"
        "<b>3. Privacidad WebAuthn:</b> No se guarda la imagen de la huella en base de datos. Se utiliza criptografía de clave asimétrica: "
        "el navegador firma un desafío con el hardware local y el backend valida la firma contra la <b>Clave Pública SHA-256</b>.",
        body_style
    ))

    code_retiro = (
        "DB::transaction(function () use ($validated, $monto) {\n"
        "    // Bloqueo exclusivo de fila en PostgreSQL\n"
        "    $cuenta = Cuenta::where('numero_cuenta', $numero)->lockForUpdate()->firstOrFail();\n"
        "    // Validación estricta de saldo disponible (RF-017)\n"
        "    if ($cuenta->saldo < $monto) {\n"
        "        abort(422, 'Saldo insuficiente. Saldo disponible: Bs. ' . number_format($cuenta->saldo, 2));\n"
        "    }\n"
        "    // Control de límite diario acumulado (RF-018)\n"
        "    if (($cuenta->retiro_acumulado_hoy + $monto) > $cuenta->limite_retiro_diario) {\n"
        "        abort(422, 'Supera el límite diario de retiro permitido.');\n"
        "    }\n"
        "    // Validación biométrica obligatoria (RF-016)\n"
        "    if ($validated['metodo_autenticacion'] === 'biometria' && empty($validated['biometric_token'])) {\n"
        "        abort(422, 'Se requiere verificación biométrica positiva de huella dactilar.');\n"
        "    }\n"
        "    $cuenta->saldo -= $monto;\n"
        "    $cuenta->retiro_acumulado_hoy += $monto;\n"
        "    $cuenta->save();\n"
        "    Retiro::create([...]);\n"
        "});"
    )
    code_retiro_table = Table([[Paragraph(code_retiro.replace('\n', '<br/>').replace(' ', '&nbsp;'), code_box)]], colWidths=[504])
    code_retiro_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(code_retiro_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 4: DEFENSA TÉCNICA DE HU-008 (PRÉSTAMOS Y AMORTIZACIÓN)
    # =========================================================================
    story.append(Paragraph("4. Defensa Técnica de HU-008: Préstamos y Motor de Amortización", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    hu08_desc = [
        [
            Paragraph(
                "<b>Historia:</b> Como ejecutivo de crédito, quiero registrar solicitudes, evaluar préstamos y simular cuotas bajo amortización francesa y alemana, para determinar la capacidad de pago y desembolsar fondos.<br/>"
                "<b>Requisitos Silabario:</b> RF-020 (Solicitud), RF-021 (Evaluación riesgo), RF-022 (Aprobación/Rechazo), RF-023 (Simulador cuota fija), RF-024 (Desembolso), RF-025 (Cobro de cuotas).<br/>"
                "<b>Controlador Responsable:</b> <code>app/Http/Controllers/PrestamoController.php</code>.",
                table_cell
            )
        ]
    ]
    hu08_table = Table(hu08_desc, colWidths=[504])
    hu08_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#f1f5f9")),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor("#047857")),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(hu08_table)
    story.append(Spacer(1, 6))

    story.append(Paragraph("Modelo Matemático de Amortización Implementado:", h2_style))
    story.append(Paragraph(
        "• <b>Sistema Francés (Cuotas Constantes):</b> La cuota fija mensual <i>C</i> se calcula mediante la fórmula financiera estándar:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;<b>C = P × [ i × (1 + i)^n ] / [ (1 + i)^n - 1 ]</b><br/>"
        "Donde <i>P</i> = Capital prestado, <i>i</i> = Tasa de interés mensual (Tasa Anual / 12), <i>n</i> = Plazo en meses.<br/>"
        "• <b>Evaluación de Capacidad de Endeudamiento (RF-021):</b> El sistema valida que la cuota no supere el <b>40% del ingreso neto</b> del solicitante (<code>(Ingresos - Egresos) * 0.40</code>).<br/>"
        "• <b>Desembolso Atómico (RF-024):</b> Al aprobarse, el backend ejecuta una transacción que cambia el estado a <code>desembolsado</code>, abona el monto total a la cuenta bancaria del prestatario y genera el plan de cuotas en la tabla <code>cuotas_amortizacion</code>.",
        body_style
    ))

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 5: GUIA DE PREGUNTAS TRAMPA DEL DOCENTE (PREGUNTAS Y RESPUESTAS)
    # =========================================================================
    story.append(Paragraph("5. Batería de Preguntas Técnicas del Docente y Respuestas de Defensa", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Preguntas frecuentes que el <b>Msc. Ing. Ligeron Rolando</b> suele formular en pre-defensas de software bancario y su argumentación técnica exacta:",
        body_style
    ))

    qa_data = [
        [
            Paragraph("<b>Pregunta de Evaluación del Docente</b>", table_header),
            Paragraph("<b>Respuesta Técnica para la Pre-Defensa (Benjamín Yucra)</b>", table_header),
        ],
        [
            Paragraph("<b>1. ¿Cómo evitas que dos cajeros retiren de la misma cuenta simultáneamente dejando saldo negativo?</b>", table_cell_bold),
            Paragraph("<i>'Utilizamos <b>bloqueo pesimista (Pessimistic Locking)</b> a nivel de motor de base de datos con PostgreSQL. En <code>RetiroController</code> ejecutamos <code>Cuenta::where(...)->lockForUpdate()</code> dentro de un bloque <code>DB::transaction()</code>. Esto genera un bloqueo <code>SELECT FOR UPDATE</code> que obliga a la segunda petición a esperar hasta que la primera confirme su débito, impidiendo cualquier lectura sucia o saldo negativo.'</i>", table_cell),
        ],
        [
            Paragraph("<b>2. ¿Qué ocurre si se apaga el servidor en medio de una transacción bancaria?</b>", table_cell_bold),
            Paragraph("<i>'Garantizamos la propiedad <b>Atomicidad (ACID)</b>. Todas las operaciones de saldo, bitácora y emisión de comprobantes se encuentran encapsuladas en <code>DB::transaction()</code>. Si el servidor se apaga o se corta la red antes del commit final, el motor PostgreSQL ejecuta automáticamente un <b>Rollback</b> completo, retornando los saldos al estado previo sin pérdida de información.'</i>", table_cell),
        ],
        [
            Paragraph("<b>3. ¿Dónde se almacena la huella digital y cómo se protege contra robos?</b>", table_cell_bold),
            Paragraph("<i>'Cumpliendo con las normativas internacionales de protección de datos biométricos, <b>nunca almacenamos imágenes de huellas ni mapas de bits en la base de datos</b>. Empleamos el protocolo <b>WebAuthn / FIDO2</b> con criptografía de curva elíptica: el sensor biométrico del cliente firma un desafío (challenge) y el backend almacena únicamente el identificador y la <b>Clave Pública SHA-256</b>. Si la base de datos fuera comprometida, es matemáticamente imposible reconstruir la huella.'</i>", table_cell),
        ],
        [
            Paragraph("<b>4. ¿Cómo garantizas el aislamiento multi-tenant entre Banco Unión y Banco Mercantil?</b>", table_cell_bold),
            Paragraph("<i>'Implementé el trait <code>BelongsToBanco</code> con un <b>Global Scope en Eloquent</b>. Cada consulta a clientes, cuentas o depósitos intercepta automáticamente la cláusula SQL agregando <code>WHERE banco_id = session()->user->banco_id</code>. De esta manera, ningún funcionario del Banco Unión puede acceder, listar ni modificar datos del Banco Mercantil Santa Cruz, ni siquiera manipulando las URLs de la aplicación.'</i>", table_cell),
        ],
        [
            Paragraph("<b>5. ¿Qué diferencia matemática hay entre el método Francés y el Alemán en los préstamos?</b>", table_cell_bold),
            Paragraph("<i>'En el <b>Sistema Francés</b> las cuotas son constantes durante todo el crédito, amortizando poco capital al inicio y más interés. En el <b>Sistema Alemán</b>, la amortización de capital es fija (<i>Capital / Meses</i>), por lo que las cuotas mensuales son <b>decrecientes</b> a medida que disminuye el interés sobre el saldo deudor. El sistema soporta ambos modelos con precisión a dos decimales y ajuste residual en la última cuota.'</i>", table_cell),
        ],
    ]
    qa_table = Table(qa_data, colWidths=[180, 324])
    qa_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(qa_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 6: GUION DE DEMOSTRACIÓN EN VIVO (EN EL SOFTWARE)
    # =========================================================================
    story.append(Paragraph("6. Guion Paso a Paso para la Demostración en Vivo en la Web", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Pasos exactos que debes realizar en la computadora frente al docente durante tu pre-defensa individual:",
        body_style
    ))

    demo_steps = [
        ("Paso 1: Inicio de Sesión Multi-Tenant", "Inicia sesión con el cajero de Banco Unión (cajero01 / Cajero@1234). Muestra en la esquina superior el logo institucional dorado y el código BUN."),
        ("Paso 2: Demostración de Depósitos (HU-005)", "Ve a 'Depósitos' -> '+ Nuevo Depósito'. Digita una cuenta activa (ej. 1000000001). Muestra cómo autocompleta el titular. Ingresa Bs. 500 en efectivo y presiona 'Procesar Depósito'. Muestra el comprobante con folio único generado."),
        ("Paso 3: Demostración de Retiro con Biometría (HU-006)", "Ve a 'Retiros' -> '+ Nuevo Retiro'. Selecciona la misma cuenta. Intenta retirar un monto superior al saldo disponible para mostrar el mensaje de error de saldo insuficiente. Luego ingresa un monto válido (Bs. 200), selecciona 'Validación Biométrica' y activa el modal WebAuthn. Al confirmar, muestra la rebaja exacta del saldo."),
        ("Paso 4: Demostración de Préstamos y Simulador (HU-008)", "Ve a 'Simulador Cuotas' en el menú. Ingresa Bs. 10,000 al 12% anual en 12 meses. Muestra la tabla de cuotas fija francesa. Luego ve a 'Préstamos y Créditos', muestra una solicitud evaluada y el botón de desembolso acreditando los fondos."),
        ("Paso 5: Evidencia de Auditoría", "Abre 'Reportes y Auditoría'. Muestra cómo cada depósito y retiro que acabas de ejecutar quedó registrado con tu usuario, fecha, hora, IP y acción inmutable."),
    ]
    demo_table_data = [[Paragraph(f"<b>{title}</b>", table_cell_bold), Paragraph(desc, table_cell)] for title, desc in demo_steps]
    demo_table = Table(demo_table_data, colWidths=[160, 344])
    demo_table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(demo_table)
    story.append(Spacer(1, 14))

    # Firmas
    firmas_data = [
        [
            Paragraph("<b>DEFENSOR INDIVIDUAL</b><br/>Benjamín Yucra<br/>Scrum Master + Backend", ParagraphStyle('Firma1', alignment=1, fontSize=8, leading=11)),
            Paragraph("<b>DOCENTE EVALUADOR</b><br/>Msc. Ing. Ligeron Rolando<br/>Docente Titular INF-312", ParagraphStyle('Firma2', alignment=1, fontSize=8, leading=11)),
        ],
        [
            Paragraph("<br/><br/>_____________________________________<br/><b>Firma del Estudiante</b>", ParagraphStyle('Firma3', alignment=1, fontSize=7.5, leading=10)),
            Paragraph("<br/><br/>_____________________________________<br/><b>Sello y Calificación de Pre-Defensa</b>", ParagraphStyle('Firma4', alignment=1, fontSize=7.5, leading=10)),
        ]
    ]
    firmas_table = Table(firmas_data, colWidths=[250, 254])
    firmas_table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#f1f5f9")),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(firmas_table)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF generado con éxito: {filename}")

if __name__ == "__main__":
    target_path = "c:/xampp/htdocs/sistemaBancario/Predefensa_Individual_Benjamin_Yucra_Backend.pdf"
    build_pdf(target_path)
    shutil.copyfile(target_path, "c:/xampp/htdocs/sistemaBancario/public/Predefensa_Individual_Benjamin_Yucra_Backend.pdf")
    shutil.copyfile(target_path, "c:/xampp/htdocs/Bancario/Predefensa_Individual_Benjamin_Yucra_Backend.pdf")
    print("PDF copiado a public/ y a Bancario/")
