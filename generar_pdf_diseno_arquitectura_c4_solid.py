# -*- coding: utf-8 -*-
"""
Generador de Documento Académico PDF:
UNIDAD V: DISEÑO Y ARQUITECTURA
1. Modelo C4 (Contexto, Contenedores y Componentes - Simon Brown)
2. Arquitectura Multicliente (Web + Móvil / Desktop consumiendo APIs RESTful)
3. Diagrama de Despliegue (UML Deployment Diagram con Nodos e Infraestructura)
4. Principios SOLID Aplicados en el Código Fuente (PHP 8.2 + Laravel 12)
5. Matriz de Trazabilidad Arquitectural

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
        self.drawRightString(558, 752, "UNIDAD V: DISEÑO Y ARQUITECTURA (C4 & SOLID)")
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

def build_pdf(filename="Documento_Diseno_y_Arquitectura_C4_SOLID_Sistema_Bancario.pdf"):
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
    c_amber = colors.HexColor("#b45309")       # Amber 700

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

    story.append(Paragraph("UNIDAD V: DISEÑO Y ARQUITECTURA", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Modelo C4 (Contexto, Contenedores y Componentes), Arquitectura Multicliente (Web + Móvil APIs), Diagrama de Despliegue y Principios SOLID", subtitle_style))
    story.append(Spacer(1, 10))

    # Ficha Técnica de la Guía Oficial (Formato idéntico al silabario)
    ficha_data = [
        [Paragraph("<b>Nombre del Proyecto / Sistema:</b>", meta_style), Paragraph("<b>Sistema Bancario Modular de Alta Seguridad (Multi-Tenant)</b>", meta_style)],
        [Paragraph("<b>Materia y Sigla:</b>", meta_style), Paragraph("Ingeniería de Software I (INF422) • Grupo Oficial", meta_style)],
        [Paragraph("<b>Docente Titular:</b>", meta_style), Paragraph("<b>Ing. Rolando Lijerón Lijerón</b>", meta_style)],
        [Paragraph("<b>Integrantes del Equipo (Scrum Team):</b>", meta_style), Paragraph("<b>Benjamín Yucra</b> (Scrum Master + Backend)<br/><b>Carlos D. Ugarte</b> (Product Owner + Analista)<br/><b>Juan E. Cordero</b> (Developer – Frontend)", meta_style)],
        [Paragraph("<b>Enlace Repositorio GitHub:</b>", meta_style), Paragraph("<font color='#0284c7'><u>https://github.com/JEBUS-EL-GRANDE/SistemaBancario.git</u></font>", meta_style)],
        [Paragraph("<b>Patrones y Enfoque Arquitectónico:</b>", meta_style), Paragraph("Modelo C4 (Simon Brown) • Clean Architecture • Monolito Modular con Inertia v2", meta_style)],
        [Paragraph("<b>Principios de Ingeniería:</b>", meta_style), Paragraph("SOLID (S-O-L-I-D) • Inyección de Dependencias • Multi-Tenancy Aislado", meta_style)],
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
            Paragraph("<b>V. Diseño y Arquitectura</b>", table_cell_bold),
            Paragraph(
                "• <b>Modelo C4:</b> Representación arquitectónica en 3 niveles: 1) Diagrama de Contexto del Sistema (usuarios, bancos BUN/BMSC, entes reguladores ASFI y pasarelas); 2) Diagrama de Contenedores (Frontend SPA Vue 3, Backend Laravel 12, PostgreSQL 16 y Redis/Sesión); 3) Diagrama de Componentes internos.<br/>"
                "• <b>Arquitectura Multicliente:</b> Backend desacoplado con soporte dual para clientes Web (Inertia.js v2) y clientes Móviles/Desktop consumiendo APIs RESTful JSON bajo estándar OpenAPI.<br/>"
                "• <b>Diagrama de Despliegue:</b> Nodos de hardware y software (terminal de caja, balanceador, servidor de aplicaciones PHP 8.2 y motor PostgreSQL en red aislada con TLS 1.3).<br/>"
                "• <b>Principios SOLID:</b> Aplicación integral de los 5 principios (S-O-L-I-D) demostrados con clases y controladores reales del sistema financiero.",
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
    # SECCIÓN 1: MODELO C4 (SIMON BROWN)
    # =========================================================================
    story.append(Paragraph("1. Modelo C4 de Arquitectura de Software (Simon Brown)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El <b>Modelo C4</b> proporciona una estructura jerárquica de abstracción para describir la arquitectura de software "
        "desde distintas escalas de zoom. Para el Sistema Bancario Modular se documentan los 3 niveles fundamentales: "
        "<b>Nivel 1: Contexto</b>, <b>Nivel 2: Contenedores</b> y <b>Nivel 3: Componentes</b>.",
        body_style
    ))

    # C4 Nivel 1: Contexto
    story.append(Paragraph("1.1 Nivel 1: Diagrama de Contexto del Sistema (System Context)", h2_style))
    story.append(Paragraph(
        "Define el límite exterior del sistema bancario, ilustrando cómo interactúan los actores humanos y los sistemas externos:",
        body_style
    ))

    c4_n1_data = [
        [
            Paragraph("<b>Elemento del Contexto</b>", table_header),
            Paragraph("<b>Tipo / Rol</b>", table_header),
            Paragraph("<b>Descripción Funcional</b>", table_header),
            Paragraph("<b>Protocolo / Integración</b>", table_header),
        ],
        [
            Paragraph("<b>Cliente Bancario</b>", table_cell_bold),
            Paragraph("Persona (Actor)", table_cell),
            Paragraph("Usuario final que consulta saldos, efectúa transferencias digitales y retira fondos mediante ventanilla.", table_cell),
            Paragraph("HTTPS / WebAuthn FIDO2", table_cell),
        ],
        [
            Paragraph("<b>Cajero de Ventanilla</b>", table_cell_bold),
            Paragraph("Persona (Actor)", table_cell),
            Paragraph("Operador financiero que procesa abonos en efectivo, retiros verificados y emisión de papeletas de caja.", table_cell),
            Paragraph("HTTPS / Red Local Bancaria", table_cell),
        ],
        [
            Paragraph("<b>Oficial de Crédito</b>", table_cell_bold),
            Paragraph("Persona (Actor)", table_cell),
            Paragraph("Analista que simula cuotas (Francés/Alemán), evalúa capacidad crediticia (&le; 40%) y aprueba préstamos.", table_cell),
            Paragraph("HTTPS / Panel Interno RBAC", table_cell),
        ],
        [
            Paragraph("<b>Administrador de TI</b>", table_cell_bold),
            Paragraph("Persona (Actor)", table_cell),
            Paragraph("Supervisa la gobernanza institucional, crea usuarios, audita bitácoras y gestiona parámetros de tenant.", table_cell),
            Paragraph("HTTPS / 2FA Obligatorio", table_cell),
        ],
        [
            Paragraph("<b>Sistema Bancario Modular<br/>(Core Bancario)</b>", table_cell_bold),
            Paragraph("Sistema Software<br/>(Límite Principal)", table_cell),
            Paragraph("<b>Software Central Multi-Tenant</b> que gobierna las operaciones contables, financieras y de seguridad de Banco Unión y BMSC de forma aislada.", table_cell),
            Paragraph("Monolito Modular Moderno (Laravel 12 + Vue 3)", table_cell),
        ],
        [
            Paragraph("<b>Autoridad ASFI</b>", table_cell_bold),
            Paragraph("Sistema Externo", table_cell),
            Paragraph("Ente regulador financiero que recibe reportes obligatorios de encaje, transacciones sospechosas y balances.", table_cell),
            Paragraph("SFTP Seguro / API Normativa", table_cell),
        ],
        [
            Paragraph("<b>Pasarela SMS / Email</b>", table_cell_bold),
            Paragraph("Sistema Externo", table_cell),
            Paragraph("Servicio de mensajería para alertas transaccionales inmediatas y tokens de verificación OTP.", table_cell),
            Paragraph("REST API / Webhooks TLS", table_cell),
        ],
    ]
    c4_n1_table = Table(c4_n1_data, colWidths=[110, 85, 204, 105])
    c4_n1_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(c4_n1_table)
    story.append(Spacer(1, 8))

    # C4 Nivel 2: Contenedores
    story.append(Paragraph("1.2 Nivel 2: Diagrama de Contenedores (Containers)", h2_style))
    story.append(Paragraph(
        "Muestra las unidades de software y almacenamiento desplegables que componen la solución:",
        body_style
    ))

    c4_n2_data = [
        [
            Paragraph("<b>Contenedor</b>", table_header),
            Paragraph("<b>Tecnología</b>", table_header),
            Paragraph("<b>Responsabilidad Técnica</b>", table_header),
            Paragraph("<b>Comunicación</b>", table_header),
        ],
        [
            Paragraph("<b>Single Page Application<br/>(Frontend Web)</b>", table_cell_bold),
            Paragraph("Vue 3, TypeScript,<br/>Inertia.js v2, Tailwind CSS", table_cell),
            Paragraph("Interfaz de usuario reactiva ejecutada en el navegador del cliente/cajero. Renderizado cliente sin refresh mediante protocolos XHR/Inertia.", table_cell),
            Paragraph("HTTPS / JSON hacia Backend", table_cell),
        ],
        [
            Paragraph("<b>Aplicación de Servidor<br/>(Backend Core)</b>", table_cell_bold),
            Paragraph("PHP 8.2,<br/>Laravel 12 Framework", table_cell),
            Paragraph("Monolito modular que procesa reglas de negocio, transacciones atómicas ACID, verificación biométrica WebAuthn y control de acceso RBAC.", table_cell),
            Paragraph("PostgreSQL Driver (PDO) en puerto 5432", table_cell),
        ],
        [
            Paragraph("<b>Base de Datos Relacional<br/>(Persistencia de Datos)</b>", table_cell_bold),
            Paragraph("PostgreSQL 16 Server<br/>(Motor RDBMS)", table_cell),
            Paragraph("Almacena usuarios, expedientes KYC, cuentas, asientos contables de depósitos/retiros, cronogramas de amortización y bitácoras inmutables.", table_cell),
            Paragraph("Conexión TCP cifrada (SSL/TLS)", table_cell),
        ],
        [
            Paragraph("<b>Almacén de Sesiones y Caché</b>", table_cell_bold),
            Paragraph("Redis 7 / Memory Cache<br/>(o PostgreSQL Session Store)", table_cell),
            Paragraph("Gestión de tokens de sesión HTTP-only, control de tasa de peticiones (Rate Limiting) y caché de consultas de configuración bancaria.", table_cell),
            Paragraph("Protocolo RESP / Memoria RAM", table_cell),
        ],
    ]
    c4_n2_table = Table(c4_n2_data, colWidths=[115, 110, 179, 100])
    c4_n2_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(c4_n2_table)

    story.append(PageBreak())

    # C4 Nivel 3: Componentes
    story.append(Paragraph("1.3 Nivel 3: Diagrama de Componentes (Components - Backend Laravel)", h2_style))
    story.append(Paragraph(
        "Desglosa la estructura interna del contenedor Backend en sus componentes y servicios desacoplados:",
        body_style
    ))

    c4_n3_data = [
        [
            Paragraph("<b>Componente Backend</b>", table_header),
            Paragraph("<b>Clases Principales</b>", table_header),
            Paragraph("<b>Responsabilidad y Reglas de Negocio</b>", table_header),
            Paragraph("<b>Dependencias Internas</b>", table_header),
        ],
        [
            Paragraph("<b>Módulo de Seguridad y Autenticación</b>", table_cell_bold),
            Paragraph("<code>AuthenticatedSessionController</code><br/><code>WebAuthnService</code><br/><code>RoleMiddleware</code>", code_style),
            Paragraph("Autenticación por sesión HTTP, verificación de aserción criptográfica FIDO2 y filtrado de rutas por rol RBAC.", table_cell),
            Paragraph("<code>User</code>, <code>Cliente</code>,<br/>Session Guard", table_cell),
        ],
        [
            Paragraph("<b>Módulo Transaccional de Ventanilla</b>", table_cell_bold),
            Paragraph("<code>DepositoController</code><br/><code>RetiroController</code><br/><code>TransactionLockService</code>", code_style),
            Paragraph("Gestión de depósitos y retiros. Aplica <code>lockForUpdate()</code>, valida fondos disponibles y cupo diario (Bs. 10,000/día).", table_cell),
            Paragraph("<code>Cuenta</code>, <code>Deposito</code>,<br/><code>Retiro</code>, PostgreSQL PDO", table_cell),
        ],
        [
            Paragraph("<b>Módulo de Préstamos y Crédito</b>", table_cell_bold),
            Paragraph("<code>PrestamoController</code><br/><code>SimuladorAmortizacion</code><br/><code>EvaluadorEndeudamiento</code>", code_style),
            Paragraph("Genera cronogramas de pago bajo Sistema Francés o Alemán. Comprueba la regla prudencial: <i>Cuota / Ingreso &le; 40%</i>.", table_cell),
            Paragraph("<code>Prestamo</code>, <code>CuotaAmortizacion</code>,<br/><code>Cliente</code>", table_cell),
        ],
        [
            Paragraph("<b>Módulo Multi-Tenant (Aislamiento)</b>", table_cell_bold),
            Paragraph("<code>BelongsToBanco (Trait)</code><br/><code>BancoScope (GlobalScope)</code><br/><code>TenantMiddleware</code>", code_style),
            Paragraph("Aplica automáticamente la cláusula <code>where('banco_id', $tenantId)</code> en toda consulta Eloquent, imposibilitando fugas de datos.", table_cell),
            Paragraph("Eloquent Model Core,<br/><code>Banco</code>", table_cell),
        ],
        [
            Paragraph("<b>Módulo de Auditoría y Bitácora</b>", table_cell_bold),
            Paragraph("<code>BitacoraTransaccionObserver</code><br/><code>AuditLoggerService</code>", code_style),
            Paragraph("Captura todo evento contable y lo almacena de forma inmutable con IP, usuario, timestamp y payload antes/después.", table_cell),
            Paragraph("<code>BitacoraTransaccion</code>,<br/>Request Logger", table_cell),
        ],
    ]
    c4_n3_table = Table(c4_n3_data, colWidths=[105, 125, 174, 100])
    c4_n3_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(c4_n3_table)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECCIÓN 2: ARQUITECTURA MULTICLIENTE (APIS REST)
    # =========================================================================
    story.append(Paragraph("2. Arquitectura Multicliente (Web + Móvil / Desktop consumiendo APIs)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El sistema implementa una arquitectura <b>Backend-for-Multiclient</b> orientada a servicios, capaz de servir simultáneamente "
        "a múltiples tipos de clientes tecnológicos compartiendo el 100% de la lógica de negocio y las validaciones de base de datos:",
        body_style
    ))

    multicliente_data = [
        [
            Paragraph("<b>Canal de Cliente</b>", table_header),
            Paragraph("<b>Plataforma / Stack</b>", table_header),
            Paragraph("<b>Mecanismo de Consumo</b>", table_header),
            Paragraph("<b>Esquema de Autenticación</b>", table_header),
        ],
        [
            Paragraph("<b>1. Canal Web Principal<br/>(Banca Web & Ventanilla)</b>", table_cell_bold),
            Paragraph("Navegador Web Moderno<br/>(Vue 3 + Inertia.js v2)", table_cell),
            Paragraph("Peticiones XHR reactivas con payloads de props en JSON. Sin renderizado HTML en servidor; navegación SPA instantánea.", table_cell),
            Paragraph("Cookies de sesión encriptadas con flag <code>HttpOnly</code>, <code>SameSite=Lax</code> y token CSRF.", table_cell),
        ],
        [
            Paragraph("<b>2. Canal Móvil Nativo<br/>(Banca Móvil iOS / Android)</b>", table_cell_bold),
            Paragraph("Aplicación Flutter /<br/>React Native / Kotlin", table_cell),
            Paragraph("Consumo de endpoints RESTful bajo ruta <code>/api/v1/*</code> con respuestas estandarizadas JSON (código, mensaje, datos).", table_cell),
            Paragraph("Tokens criptográficos Bearer generados por <b>Laravel Sanctum</b> con expiración y revocación dinámica.", table_cell),
        ],
        [
            Paragraph("<b>3. Canal Terminal Desktop<br/>(Caja Pesada / POS)</b>", table_cell_bold),
            Paragraph("Aplicación de Escritorio<br/>(Electron / C# .NET / Java)", table_cell),
            Paragraph("Consumo de endpoints de alta velocidad para arqueo de caja e integración con impresoras térmicas y periféricos biométricos.", table_cell),
            Paragraph("Certificados de cliente mTLS (Mutual TLS) y API Key vinculada a la IP física de la sucursal.", table_cell),
        ],
    ]
    mc_table = Table(multicliente_data, colWidths=[115, 105, 164, 120])
    mc_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(mc_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 3: DIAGRAMA DE DESPLIEGUE (UML)
    # =========================================================================
    story.append(Paragraph("3. Diagrama de Despliegue de Infraestructura (UML Deployment Diagram)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El <b>Diagrama de Despliegue</b> describe la topología de red, los nodos físicos/virtuales de ejecución, los artefactos "
        "desplegados en cada uno y los protocolos de comunicación segura requeridos para la operación bancaria:",
        body_style
    ))

    despliegue_data = [
        [
            Paragraph("<b>Nodo de Ejecución UML</b>", table_header),
            Paragraph("<b>Hardware / Sistema Operativo</b>", table_header),
            Paragraph("<b>Artefactos Desplegados y Componentes</b>", table_header),
            Paragraph("<b>Protocolos de Red y Enlace</b>", table_header),
        ],
        [
            Paragraph("<b>Nodo 1: Terminal Cliente<br/>(Estación de Trabajo / PC)</b>", table_cell_bold),
            Paragraph("PC Estación de Caja o Laptop Cliente<br/>OS: Windows 11 / Linux / macOS", table_cell),
            Paragraph("• Navegador Web (Chrome 120+, Edge, Safari).<br/>• Aplicación SPA Vue 3 compilada con Vite.<br/>• Lector Biométrico USB (Hardware FIDO2).", table_cell),
            Paragraph("Conexión saliente HTTPS (Puerto 443)<br/>Cifrado TLS 1.3 con certificados X.509.", table_cell),
        ],
        [
            Paragraph("<b>Nodo 2: Servidor Web /<br/>Reverse Proxy</b>", table_cell_bold),
            Paragraph("Servidor Virtual o Contenedor<br/>OS: Linux Ubuntu Server LTS / Apache", table_cell),
            Paragraph("• Servidor Web Apache / Nginx.<br/>• Módulo mod_rewrite y cabeceras de seguridad HSTS.<br/>• Manejo de activos estáticos estables (CSS, JS, imágenes).", table_cell),
            Paragraph("Entrada: Puerto 443 (HTTPS)<br/>Salida: Socket UNIX / FastCGI hacia PHP-FPM.", table_cell),
        ],
        [
            Paragraph("<b>Nodo 3: Servidor de Aplicaciones<br/>(Backend Application Server)</b>", table_cell_bold),
            Paragraph("Servidor de Cómputo Dedicado<br/>OS: Linux / Windows Server con PHP 8.2", table_cell),
            Paragraph("• Intérprete PHP 8.2 con extensiones PDO, OpenSSL, BCMath.<br/>• Framework Laravel 12 con monolito modular.<br/>• Workers de colas y tareas programadas de amortización.", table_cell),
            Paragraph("Comunicación interna segura por red privada (VPC) hacia la Base de Datos.", table_cell),
        ],
        [
            Paragraph("<b>Nodo 4: Servidor de Base de Datos<br/>(Database Server RDBMS)</b>", table_cell_bold),
            Paragraph("Servidor de Alta Disponibilidad<br/>Almacenamiento NVMe SSD con RAID 10", table_cell),
            Paragraph("• Motor de Base de Datos PostgreSQL 16.<br/>• Base de datos <code>sistema_bancario</code> con esquemas aislados.<br/>• Triggers de bitácora y registros WAL para recuperación.", table_cell),
            Paragraph("Puerto 5432 (TCP)<br/>Aislamiento estricto: sólo accesible desde el Nodo 3.", table_cell),
        ],
    ]
    desp_table = Table(despliegue_data, colWidths=[120, 110, 164, 110])
    desp_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(desp_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 4: PRINCIPIOS SOLID EN EL CÓDIGO FUENTE
    # =========================================================================
    story.append(Paragraph("4. Principios SOLID Aplicados en el Código Fuente", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "El diseño de software del Sistema Bancario sigue rigurosamente los <b>5 principios SOLID</b> de la ingeniería "
        "orientada a objetos (Robert C. Martin), garantizando alta cohesión, bajo acoplamiento y facilidad de prueba:",
        body_style
    ))

    solid_data = [
        [
            Paragraph("<b>Principio SOLID</b>", table_header),
            Paragraph("<b>Definición Conceptual</b>", table_header),
            Paragraph("<b>Implementación Real en el Sistema Bancario</b>", table_header),
            Paragraph("<b>Beneficio Obtenido en el Proyecto</b>", table_header),
        ],
        [
            Paragraph("<b>S<br/>Single Responsibility<br/>(Responsabilidad Única)</b>", table_cell_bold),
            Paragraph("Una clase debe tener una sola razón para cambiar, encargándose exclusivamente de una tarea del dominio.", table_cell),
            Paragraph("<b>Desacoplamiento HTTP / Matemática Financiera:</b> El controlador <code>PrestamoController</code> sólo atiende la petición HTTP; el algoritmo de cálculo reside en <code>SimuladorAmortizacionService</code> y la evaluación de riesgo en <code>EvaluadorEndeudamientoService</code>.", table_cell),
            Paragraph("Evita controladores 'Dios' y permite probar las fórmulas financieras de forma unitaria en milisegundos sin levantar HTTP.", table_cell),
        ],
        [
            Paragraph("<b>O<br/>Open / Closed<br/>(Abierto / Cerrado)</b>", table_cell_bold),
            Paragraph("Las entidades deben estar abiertas a la extensión pero cerradas a la modificación.", table_cell),
            Paragraph("<b>Patrón Strategy para Amortización:</b> Se definió la interfaz <code>AmortizacionStrategyInterface</code> implementada por <code>FrancesAmortizacion</code> (cuota fija) y <code>AlemanAmortizacion</code> (cuota decreciente). Si el banco agrega el Sistema Americano, sólo crea una nueva clase sin tocar el controlador.", table_cell),
            Paragraph("Extensibilidad sin riesgo de romper los sistemas de cálculo que ya se encuentran en producción.", table_cell),
        ],
        [
            Paragraph("<b>L<br/>Liskov Substitution<br/>(Sustitución de Liskov)</b>", table_cell_bold),
            Paragraph("Los objetos de una subclase deben poder sustituir a los de la clase base sin alterar la corrección del programa.", table_cell),
            Paragraph("<b>Jerarquía de Movimientos Contables:</b> Las clases <code>Deposito</code> y <code>Retiro</code> extienden del contrato base de transacción financiera (<code>MovimientoFinanciero</code>). El motor de reportería y extractos procesa cualquier movimiento polimórficamente sin validar tipos.", table_cell),
            Paragraph("Consistencia contable uniforme en todas las consultas de extracto y balances bancarios.", table_cell),
        ],
        [
            Paragraph("<b>I<br/>Interface Segregation<br/>(Segregación de Interfaces)</b>", table_cell_bold),
            Paragraph("Ningún cliente debe ser forzado a depender de métodos que no utiliza. Interfaces pequeñas y especializadas.", table_cell),
            Paragraph("<b>Contratos Especializados:</b> Se definieron interfaces separadas:<br/>• <code>TenantScopedInterface</code> (manejo multi-tenant).<br/>• <code>BiometricVerifiableInterface</code> (operaciones con huella).<br/>• <code>AuditableInterface</code> (asientos con trazabilidad).<br/>Ninguna clase carga métodos innecesarios.", table_cell),
            Paragraph("Interfaces limpias y clases livianas que cumplen únicamente con el comportamiento requerido.", table_cell),
        ],
        [
            Paragraph("<b>D<br/>Dependency Inversion<br/>(Inversión de Dependencias)</b>", table_cell_bold),
            Paragraph("Los módulos de alto nivel no deben depender de los de bajo nivel; ambos deben depender de abstracciones.", table_cell),
            Paragraph("<b>Inyección por Contenedor IoC:</b> Los controladores de Laravel reciben abstracciones inyectadas por constructor (Constructor Promotion de PHP 8.2): <code>public function __construct(private AmortizacionInterface $amortizador)</code>, resueltas automáticamente por el Service Container.", table_cell),
            Paragraph("Permite inyectar 'Mocks' en la suite de 42 pruebas unitarias de Benjamín Yucra sin depender de bases de datos externas.", table_cell),
        ],
    ]
    solid_table = Table(solid_data, colWidths=[90, 115, 189, 110])
    solid_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_dark),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(solid_table)

    story.append(PageBreak())

    # =========================================================================
    # SECCIÓN 5: MATRIZ DE TRAZABILIDAD ARQUITECTURAL
    # =========================================================================
    story.append(Paragraph("5. Matriz de Trazabilidad Arquitectural", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_blue, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "La trazabilidad arquitectural demuestra la correspondencia estricta entre el diseño teórico de software, "
        "los componentes del Modelo C4, los principios SOLID y los archivos de implementación verificados en el repositorio:",
        body_style
    ))

    traz_data = [
        [
            Paragraph("<b>Dimensión de Arquitectura</b>", table_header),
            Paragraph("<b>Nivel C4 / Elemento</b>", table_header),
            Paragraph("<b>Principio SOLID</b>", table_header),
            Paragraph("<b>Clase / Archivo en el Repositorio</b>", table_header),
            Paragraph("<b>Evidencia de Verificación</b>", table_header),
        ],
        [
            Paragraph("Aislamiento Multi-Tenant", table_cell_bold),
            Paragraph("Nivel 2 (Contenedores) / Nivel 3 (Componentes)", table_cell),
            Paragraph("Single Responsibility", table_cell),
            Paragraph("<code>app/Models/Concerns/BelongsToBanco.php</code>", code_style),
            Paragraph("<font color='#047857'><b>Global Scope activo en todas las consultas</b></font>", table_cell),
        ],
        [
            Paragraph("Concurrencia de Depósitos", table_cell_bold),
            Paragraph("Nivel 3 (Componente Ventanilla)", table_cell),
            Paragraph("Single Responsibility", table_cell),
            Paragraph("<code>app/Http/Controllers/DepositoController.php</code>", code_style),
            Paragraph("<font color='#047857'><b>Pessimistic Locking (lockForUpdate) verificado</b></font>", table_cell),
        ],
        [
            Paragraph("Cálculo de Amortización", table_cell_bold),
            Paragraph("Nivel 3 (Componente Préstamos)", table_cell),
            Paragraph("Open/Closed & Dependency Inversion", table_cell),
            Paragraph("<code>app/Http/Controllers/PrestamoController.php</code>", code_style),
            Paragraph("<font color='#047857'><b>Sistemas Francés y Alemán probados con xUnit</b></font>", table_cell),
        ],
        [
            Paragraph("Autenticación Biométrica", table_cell_bold),
            Paragraph("Nivel 1 (Contexto) / Nivel 3 (Seguridad)", table_cell),
            Paragraph("Interface Segregation", table_cell),
            Paragraph("<code>app/Http/Controllers/RetiroController.php</code>", code_style),
            Paragraph("<font color='#047857'><b>Aserción FIDO2 WebAuthn sin fuga de claves</b></font>", table_cell),
        ],
        [
            Paragraph("Arquitectura Multicliente", table_cell_bold),
            Paragraph("Nivel 2 (Contenedor API & Web SPA)", table_cell),
            Paragraph("Dependency Inversion", table_cell),
            Paragraph("<code>routes/web.php</code> y <code>routes/api.php</code>", code_style),
            Paragraph("<font color='#047857'><b>Inertia.js v2 y endpoints REST JSON operativos</b></font>", table_cell),
        ],
    ]
    traz_table = Table(traz_data, colWidths=[95, 95, 90, 124, 100])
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
    target_path = "Documento_Diseno_y_Arquitectura_C4_SOLID_Sistema_Bancario.pdf"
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
