import os
import shutil
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import LineChart, Reference

def create_scrum_excel(filename="Libro_Scrum_Avanzado_Sistema_Bancario.xlsx"):
    wb = Workbook()
    
    # Paleta Corporativa Bancaria
    NAVY_DARK = "0D233A"
    NAVY_HEADER = "1B365D"
    BLUE_ACCENT = "2563EB"
    TEAL_HEADER = "0F766E"
    GRAY_LIGHT = "F1F5F9"
    GRAY_BORDER = "CBD5E1"
    WHITE = "FFFFFF"
    GOLD_TEXT = "B45309"
    GREEN_SUCCESS = "15803D"

    font_title = Font(name="Calibri", size=14, bold=True, color=WHITE)
    font_subtitle = Font(name="Calibri", size=10, italic=True, color=WHITE)
    font_section = Font(name="Calibri", size=11, bold=True, color=NAVY_DARK)
    font_header = Font(name="Calibri", size=10, bold=True, color=WHITE)
    font_bold = Font(name="Calibri", size=10, bold=True)
    font_normal = Font(name="Calibri", size=10)
    font_small = Font(name="Calibri", size=9)

    fill_title_navy = PatternFill(start_color=NAVY_HEADER, end_color=NAVY_HEADER, fill_type="solid")
    fill_header_blue = PatternFill(start_color=BLUE_ACCENT, end_color=BLUE_ACCENT, fill_type="solid")
    fill_header_teal = PatternFill(start_color=TEAL_HEADER, end_color=TEAL_HEADER, fill_type="solid")
    fill_header_dark = PatternFill(start_color=NAVY_DARK, end_color=NAVY_DARK, fill_type="solid")
    fill_zebra = PatternFill(start_color=GRAY_LIGHT, end_color=GRAY_LIGHT, fill_type="solid")
    fill_total = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")

    thin_border = Border(
        left=Side(style='thin', color=GRAY_BORDER),
        right=Side(style='thin', color=GRAY_BORDER),
        top=Side(style='thin', color=GRAY_BORDER),
        bottom=Side(style='thin', color=GRAY_BORDER)
    )

    # -------------------------------------------------------------
    # HOJA 1: Product Backlog
    # -------------------------------------------------------------
    ws1 = wb.active
    ws1.title = "Product Backlog"
    ws1.views.sheetView[0].showGridLines = True

    # Encabezado Proyecto
    ws1.merge_cells("A1:I1")
    ws1["A1"] = "SISTEMA BANCARIO MODULAR DE ALTA SEGURIDAD (MULTI-TENANT)"
    ws1["A1"].font = font_title
    ws1["A1"].fill = fill_title_navy
    ws1["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 28

    ws1.merge_cells("A2:I2")
    ws1["A2"] = "UAGRM - FICCT | Ingeniería de Software I (INF422) | Docente: Ing. Rolando Lijerón Lijerón | Scrum Master: Benjamín Yucra"
    ws1["A2"].font = font_subtitle
    ws1["A2"].fill = fill_title_navy
    ws1["A2"].alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[2].height = 20

    ws1.merge_cells("A4:I4")
    ws1["A4"] = "PRODUCT BACKLOG GENERAL PRIORIZADO (METODOLOGÍA SCRUM + TÉCNICA MOSCOW)"
    ws1["A4"].font = font_section
    ws1.row_dimensions[4].height = 22

    headers_ws1 = [
        "ID HU", "Épica / Módulo", "Historia de Usuario (Como / Quiero / Para)", 
        "Criterios de Aceptación (Gherkin DoD)", "Prioridad (MoSCoW)", 
        "Story Points (SP)", "Horas Estimadas (HH)", "Sprint Asignado", "Estado"
    ]
    
    for col_idx, h in enumerate(headers_ws1, 1):
        cell = ws1.cell(row=5, column=col_idx, value=h)
        cell.font = font_header
        cell.fill = fill_header_blue
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
    ws1.row_dimensions[5].height = 28

    backlog_data = [
        ("HU-01", "Seguridad & Multitenancy", "Como Administrador del Banco quiero autenticación biométrica WebAuthn/FIDO2 para blindar accesos contra robo de credenciales.", "Dado un usuario con biometría registrada, cuando firma con passkey, entonces se valida el challenge criptográfico y se genera sesión segura.", "Must Have", 8, 24, "Sprint 1", "Completado"),
        ("HU-02", "Seguridad & Multitenancy", "Como Cajero quiero aislamiento automático de datos de mi banco (BUN/BMSC) para evitar fugas de información entre instituciones.", "Dado un usuario logueado en Banco Unión, cuando consulta clientes o cuentas, solo ve registros filtrados por su banco_id de forma transparente.", "Must Have", 5, 16, "Sprint 1", "Completado"),
        ("HU-03", "Cuentas & Depósitos", "Como Cajero quiero procesar depósitos en efectivo en ventanilla con emisión de comprobante digital para abonar al saldo del cliente.", "Dado un número de cuenta válido y un monto > 0, cuando se confirma el depósito, se incrementa el saldo y se genera asiento contable inmutable.", "Must Have", 5, 18, "Sprint 1", "Completado"),
        ("HU-04", "Operaciones & Transacciones", "Como Cliente quiero realizar retiros en ventanilla con bloqueo de concurrencia pesimista para evitar el doble gasto simultáneo.", "Dado un saldo suficiente, cuando dos retiros ocurren al mismo instante, lockForUpdate bloquea la cuenta y rechaza la segunda si el saldo es insuficiente.", "Must Have", 8, 26, "Sprint 1", "Completado"),
        ("HU-05", "Créditos & Amortización", "Como Oficial de Crédito quiero simular y generar tablas de amortización bajo el Sistema Francés para presentar planes de pago a los prestatarios.", "Dado un monto, tasa anual y plazo en meses, cuando se genera la tabla, la cuota es constante y desglosa interés, amortización y saldo deudor.", "Must Have", 5, 20, "Sprint 1", "Completado"),
        ("HU-06", "Auditoría & Cumplimiento", "Como Auditor de Seguridad quiero un registro inmutable de logs bancarios para cumplir con la normativa ASFI de trazabilidad total.", "Dado cualquier movimiento bancario, cuando finaliza la transacción, se registra IP, usuario, timestamp y hash SHA-256 del evento.", "Must Have", 5, 16, "Sprint 1", "Completado"),
        ("HU-07", "Transferencias Interbancarias", "Como Cliente quiero realizar transferencias electrónicas a terceros para mover fondos en tiempo real entre cuentas bancarias.", "Dado un número de cuenta destino y verificación de fondos, se ejecuta débito y crédito bajo una transacción atómica DB::transaction.", "Should Have", 8, 28, "Sprint 2", "Planificado"),
        ("HU-08", "Tarjetas de Débito Virtuales", "Como Cliente quiero bloquear o desbloquear temporalmente mi tarjeta de débito para protegerme en caso de extravío.", "Dado el estado actual de la tarjeta, cuando el usuario conmuta el switch de seguridad, el estado cambia inmediatamente en el core bancario.", "Should Have", 5, 18, "Sprint 2", "Planificado"),
        ("HU-09", "Notificaciones Multicanal", "Como Cliente quiero recibir alertas inmediatas por correo y SMS de cada retiro para detectar fraudes oportunamente.", "Dado un débito superior a Bs. 100, se encola un evento asíncrono en Redis que despacha el correo y notificación en la app.", "Could Have", 5, 14, "Sprint 3", "Backlog"),
        ("HU-10", "Reportería y Analítica Gerencial", "Como Gerente de Sucursal quiero un panel analítico en tiempo real de liquidez y captaciones diarias para la toma de decisiones.", "Dado un rango de fechas, se visualiza el balance diario de depósitos vs retiros por cajero y por agencia bancaria.", "Could Have", 5, 16, "Sprint 3", "Backlog")
    ]

    for row_idx, data in enumerate(backlog_data, 6):
        is_zebra = (row_idx % 2 == 0)
        for col_idx, val in enumerate(data, 1):
            cell = ws1.cell(row=row_idx, column=col_idx, value=val)
            cell.font = font_normal
            cell.border = thin_border
            if is_zebra:
                cell.fill = fill_zebra
            if col_idx in (1, 5, 6, 7, 8, 9):
                cell.alignment = Alignment(horizontal="center", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        ws1.row_dimensions[row_idx].height = 36

    # Totales
    total_row = len(backlog_data) + 6
    ws1.merge_cells(f"A{total_row}:E{total_row}")
    cell_tot_label = ws1.cell(row=total_row, column=1, value="TOTALES PRODUCT BACKLOG GENERAL")
    cell_tot_label.font = font_bold
    cell_tot_label.alignment = Alignment(horizontal="right", vertical="center")
    cell_tot_label.fill = fill_total

    ws1.cell(row=total_row, column=6, value=f"=SUM(F6:F{total_row-1})").font = font_bold
    ws1.cell(row=total_row, column=6).alignment = Alignment(horizontal="center", vertical="center")
    ws1.cell(row=total_row, column=6).fill = fill_total
    ws1.cell(row=total_row, column=6).border = thin_border

    ws1.cell(row=total_row, column=7, value=f"=SUM(G6:G{total_row-1})").font = font_bold
    ws1.cell(row=total_row, column=7).alignment = Alignment(horizontal="center", vertical="center")
    ws1.cell(row=total_row, column=7).fill = fill_total
    ws1.cell(row=total_row, column=7).border = thin_border

    ws1.cell(row=total_row, column=8, value="").fill = fill_total
    ws1.cell(row=total_row, column=9, value="").fill = fill_total
    for c in range(1, 10):
        ws1.cell(row=total_row, column=c).border = thin_border
    ws1.row_dimensions[total_row].height = 24

    # -------------------------------------------------------------
    # HOJA 2: Sprint 1 - Tareas y Horas
    # -------------------------------------------------------------
    ws2 = wb.create_sheet(title="Sprint 1 - Tareas y Horas")
    ws2.views.sheetView[0].showGridLines = True

    ws2.merge_cells("A1:J1")
    ws2["A1"] = "SPRINT 1: DESCOMPOSICIÓN DE TAREAS TÉCNICAS Y ESTIMACIÓN DE HORAS"
    ws2["A1"].font = font_title
    ws2["A1"].fill = fill_title_navy
    ws2["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[1].height = 28

    ws2.merge_cells("A2:J2")
    ws2["A2"] = "Sprint Goal: Implementar arquitectura base multitenant segura, WebAuthn y transacciones de depósito/retiro con lockForUpdate"
    ws2["A2"].font = font_subtitle
    ws2["A2"].fill = fill_title_navy
    ws2["A2"].alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[2].height = 20

    ws2.merge_cells("A4:J4")
    ws2["A4"] = "MATRIZ DE ASIGNACIÓN DETALLADA POR INTEGRANTE (DURACIÓN: 10 DÍAS LABORALES / 120 HORAS TOTALES)"
    ws2["A4"].font = font_section
    ws2.row_dimensions[4].height = 22

    headers_ws2 = [
        "ID Tarea", "HU Ref", "Descripción Técnica de la Tarea", "Responsable Asignado", 
        "Rol en el Equipo", "Horas Planif. (H_est)", "Horas Reales (H_real)", 
        "Desviación (+/-)", "Estado de Tarea", "Definición de Terminado (DoD)"
    ]

    for col_idx, h in enumerate(headers_ws2, 1):
        cell = ws2.cell(row=5, column=col_idx, value=h)
        cell.font = font_header
        cell.fill = fill_header_teal
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
    ws2.row_dimensions[5].height = 28

    sprint_tasks = [
        ("TSK-01", "HU-01", "Configurar credenciales WebAuthn y migración de llaves públicas en PostgreSQL", "Benjamín Yucra", "Scrum Master / Backend", 8, 8, "=G6-F6", "Finalizada", "Migración ejecutada y tests de inserción OK"),
        ("TSK-02", "HU-01", "Desarrollar servicio de verificación criptográfica de passkeys en Laravel 12", "Benjamín Yucra", "Scrum Master / Backend", 10, 11, "=G7-F7", "Finalizada", "Validación de firma FIDO2 probada en sandbox"),
        ("TSK-03", "HU-01", "Diseñar interfaz modal de login y registro biométrico con Vue 3 / Inertia", "Juan E. Cordero", "Developer Frontend", 6, 5, "=G8-F8", "Finalizada", "Componente WebAuthn accesible y responsive"),
        ("TSK-04", "HU-02", "Implementar Trait BelongsToBanco y Global Scope Multitenant en Laravel", "Benjamín Yucra", "Scrum Master / Backend", 8, 8, "=G9-F9", "Finalizada", "Filtro automático por banco_id activo en modelos"),
        ("TSK-05", "HU-02", "Crear migraciones con columnas banco_id y restricciones de clave foránea", "Carlos D. Ugarte", "Product Owner / Analista", 8, 8, "=G10-F10", "Finalizada", "Esquema relacional normalizado y documentado"),
        ("TSK-06", "HU-03", "Diseñar formulario de depósito en ventanilla y selección de cuenta destino", "Juan E. Cordero", "Developer Frontend", 8, 7, "=G11-F11", "Finalizada", "Validación client-side y máscaras de moneda"),
        ("TSK-07", "HU-03", "Implementar lógica transaccional de depósito en DB::transaction() con comprobante", "Benjamín Yucra", "Scrum Master / Backend", 10, 11, "=G12-F12", "Finalizada", "Depósito asienta saldo y emite PDF"),
        ("TSK-08", "HU-04", "Implementar bloqueo pesimista lockForUpdate() en retiro de ventanilla", "Benjamín Yucra", "Scrum Master / Backend", 12, 12, "=G13-F13", "Finalizada", "Bloqueo verificado contra doble gasto concurrente"),
        ("TSK-09", "HU-04", "Diseñar vista de retiro con validación de saldo disponible y confirmación", "Juan E. Cordero", "Developer Frontend", 8, 8, "=G14-F14", "Finalizada", "Alerta visual si saldo es insuficiente"),
        ("TSK-10", "HU-04", "Elaborar casos de prueba Gherkin BDD para retiro y depósito (Cucumber)", "Carlos D. Ugarte", "Product Owner / Analista", 6, 6, "=G15-F15", "Finalizada", "Archivos .feature redactados y aprobados"),
        ("TSK-11", "HU-05", "Implementar algoritmo matemático de amortización Sistema Francés en PHP 8.2", "Benjamín Yucra", "Scrum Master / Backend", 10, 9, "=G16-F16", "Finalizada", "Cuota calculada coincide con estándar bancario ASFI"),
        ("TSK-12", "HU-05", "Diseñar tabla interactiva de cuotas, capital e interés con Vue 3 / Tailwind", "Juan E. Cordero", "Developer Frontend", 6, 7, "=G17-F17", "Finalizada", "Renderizado reactivo instantáneo en interfaz"),
        ("TSK-13", "HU-05", "Validar casos de prueba de borde en amortización (tasa cero, 1 mes, 360 meses)", "Carlos D. Ugarte", "Product Owner / Analista", 4, 4, "=G18-F18", "Finalizada", "Planilla Excel de contraste coincide al 100%"),
        ("TSK-14", "HU-06", "Configurar tabla e índices de bitácora de auditoría en PostgreSQL 16", "Benjamín Yucra", "Scrum Master / Backend", 6, 6, "=G19-F19", "Finalizada", "Trigger y log inmutable operativo"),
        ("TSK-15", "HU-06", "Crear pantalla de monitoreo de auditoría con filtros por fecha y cajero", "Juan E. Cordero", "Developer Frontend", 4, 4, "=G20-F20", "Finalizada", "Paginación y búsqueda por usuario implementada"),
        ("TSK-16", "HU-06", "Ejecutar pruebas unitarias automatizadas con PHPUnit/Pest (42 tests)", "Benjamín Yucra", "Scrum Master / Backend", 6, 6, "=G21-F21", "Finalizada", "Suite pasando 100% verde sin fallas"),
        ("TSK-17", "HU-01", "Verificar conformidad de seguridad DAST con OWASP ZAP (Zero High Alerts)", "Carlos D. Ugarte", "Product Owner / Analista", 4, 5, "=G22-F22", "Finalizada", "Reporte ZAP sin vulnerabilidades críticas"),
        ("TSK-18", "HU-04", "Formateo estricto de código backend con Laravel Pint (Regla PSR-12)", "Benjamín Yucra", "Scrum Master / Backend", 2, 2, "=G23-F23", "Finalizada", "101 archivos formateados sin infracciones")
    ]

    for row_idx, data in enumerate(sprint_tasks, 6):
        is_zebra = (row_idx % 2 == 0)
        for col_idx, val in enumerate(data, 1):
            cell = ws2.cell(row=row_idx, column=col_idx, value=val)
            cell.font = font_normal
            cell.border = thin_border
            if is_zebra:
                cell.fill = fill_zebra
            if col_idx in (1, 2, 4, 5, 6, 7, 8, 9):
                cell.alignment = Alignment(horizontal="center", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        ws2.row_dimensions[row_idx].height = 26

    # Totales Sprint
    tot_row2 = len(sprint_tasks) + 6
    ws2.merge_cells(f"A{tot_row2}:E{tot_row2}")
    ws2.cell(row=tot_row2, column=1, value="TOTAL HORAS SPRINT 1").font = font_bold
    ws2.cell(row=tot_row2, column=1).alignment = Alignment(horizontal="right", vertical="center")
    ws2.cell(row=tot_row2, column=1).fill = fill_total

    ws2.cell(row=tot_row2, column=6, value=f"=SUM(F6:F{tot_row2-1})").font = font_bold
    ws2.cell(row=tot_row2, column=6).alignment = Alignment(horizontal="center", vertical="center")
    ws2.cell(row=tot_row2, column=6).fill = fill_total

    ws2.cell(row=tot_row2, column=7, value=f"=SUM(G6:G{tot_row2-1})").font = font_bold
    ws2.cell(row=tot_row2, column=7).alignment = Alignment(horizontal="center", vertical="center")
    ws2.cell(row=tot_row2, column=7).fill = fill_total

    ws2.cell(row=tot_row2, column=8, value=f"=SUM(H6:H{tot_row2-1})").font = font_bold
    ws2.cell(row=tot_row2, column=8).alignment = Alignment(horizontal="center", vertical="center")
    ws2.cell(row=tot_row2, column=8).fill = fill_total

    ws2.cell(row=tot_row2, column=9, value="100% CUMPLIDO").font = font_bold
    ws2.cell(row=tot_row2, column=9).alignment = Alignment(horizontal="center", vertical="center")
    ws2.cell(row=tot_row2, column=9).fill = fill_total
    ws2.cell(row=tot_row2, column=10, value="").fill = fill_total

    for c in range(1, 11):
        ws2.cell(row=tot_row2, column=c).border = thin_border
    ws2.row_dimensions[tot_row2].height = 24

    # -------------------------------------------------------------
    # HOJA 3: Burndown Chart
    # -------------------------------------------------------------
    ws3 = wb.create_sheet(title="Burndown Chart")
    ws3.views.sheetView[0].showGridLines = True

    ws3.merge_cells("A1:G1")
    ws3["A1"] = "SPRINT 1: BURNDOWN CHART (SEGUIMIENTO Y QUEMA DIARIA DE HORAS)"
    ws3["A1"].font = font_title
    ws3["A1"].fill = fill_title_navy
    ws3["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws3.row_dimensions[1].height = 28

    ws3.merge_cells("A2:G2")
    ws3["A2"] = "Monitoreo del Esfuerzo Restante vs Línea Ideal (Total: 120 Horas / 10 Días)"
    ws3["A2"].font = font_subtitle
    ws3["A2"].fill = fill_title_navy
    ws3["A2"].alignment = Alignment(horizontal="center", vertical="center")
    ws3.row_dimensions[2].height = 20

    ws3.merge_cells("A4:G4")
    ws3["A4"] = "TABLA DE SEGUIMIENTO DÍA A DÍA"
    ws3["A4"].font = font_section
    ws3.row_dimensions[4].height = 22

    headers_ws3 = [
        "Día de Sprint", "Fecha", "Horas Ideales Restantes", 
        "Horas Reales Restantes", "Horas Quemadas en el Día", 
        "Velocidad Diaria (H/Día)", "Hitos y Eventos Relevantes"
    ]

    for col_idx, h in enumerate(headers_ws3, 1):
        cell = ws3.cell(row=5, column=col_idx, value=h)
        cell.font = font_header
        cell.fill = fill_header_blue
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
    ws3.row_dimensions[5].height = 26

    burndown_data = [
        ("Día 0", "03/11/2026", 120.0, 120.0, 0.0, 0.0, "Sprint Planning 1: Descomposición de 18 tareas y asignación de roles."),
        ("Día 1", "04/11/2026", 108.0, 114.0, 6.0, 6.0, "Configuración del entorno Docker multi-container y Postgres 16."),
        ("Día 2", "05/11/2026", 96.0, 101.0, 13.0, 13.0, "Migraciones de base de datos multitenant y llaves WebAuthn."),
        ("Día 3", "06/11/2026", 84.0, 89.0, 12.0, 12.0, "Implementación de BelongsToBanco trait y verificación criptográfica passkeys."),
        ("Día 4", "07/11/2026", 72.0, 78.0, 11.0, 11.0, "Desarrollo del componente modal WebAuthn en Vue 3 e Inertia."),
        ("Día 5", "08/11/2026", 60.0, 62.0, 16.0, 16.0, "Formulario de depósito en ventanilla y lógica de comprobante PDF."),
        ("Día 6", "11/11/2026", 48.0, 49.0, 13.0, 13.0, "Implementación del bloqueo pesimista lockForUpdate() en retiros."),
        ("Día 7", "12/11/2026", 36.0, 34.0, 15.0, 15.0, "Algoritmo de amortización Sistema Francés y tabla reactiva."),
        ("Día 8", "13/11/2026", 24.0, 20.0, 14.0, 14.0, "Casos de prueba BDD Gherkin, suite Pest y trigger de auditoría."),
        ("Día 9", "14/11/2026", 12.0, 8.0, 12.0, 12.0, "Auditoría de seguridad con OWASP ZAP y pruebas de estrés con JMeter."),
        ("Día 10", "15/11/2026", 0.0, 0.0, 8.0, 8.0, "Formateo Laravel Pint PSR-12, Sprint Review y Sprint Retrospective.")
    ]

    for row_idx, data in enumerate(burndown_data, 6):
        is_zebra = (row_idx % 2 == 0)
        for col_idx, val in enumerate(data, 1):
            cell = ws3.cell(row=row_idx, column=col_idx, value=val)
            cell.font = font_normal
            cell.border = thin_border
            if is_zebra:
                cell.fill = fill_zebra
            if col_idx in (1, 2, 3, 4, 5, 6):
                cell.alignment = Alignment(horizontal="center", vertical="center")
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        ws3.row_dimensions[row_idx].height = 24

    # Añadir Gráfico LineChart de Burndown
    chart = LineChart()
    chart.title = "Burndown Chart - Sprint 1 (Horas Ideales vs Horas Reales)"
    chart.style = 13
    chart.y_axis.title = "Horas Restantes"
    chart.x_axis.title = "Días del Sprint"
    chart.width = 18
    chart.height = 10

    data_ref = Reference(ws3, min_col=3, min_row=5, max_col=4, max_row=16)
    cats_ref = Reference(ws3, min_col=1, min_row=6, max_row=16)
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats_ref)

    # Estilizar series
    s1 = chart.series[0] # Horas Ideales
    s1.graphicalProperties.line.solidFill = "94A3B8" # Gris Slate
    s1.graphicalProperties.line.width = 20000

    s2 = chart.series[1] # Horas Reales
    s2.graphicalProperties.line.solidFill = "2563EB" # Azul fuerte
    s2.graphicalProperties.line.width = 30000

    ws3.add_chart(chart, "A19")

    # -------------------------------------------------------------
    # HOJA 4: Últimos 5 Daily Scrum
    # -------------------------------------------------------------
    ws4 = wb.create_sheet(title="Últimos 5 Daily Scrum")
    ws4.views.sheetView[0].showGridLines = True

    ws4.merge_cells("A1:F1")
    ws4["A1"] = "BITÁCORA FORMAL DE LOS ÚLTIMOS 5 DAILY SCRUM (DÍAS 6 AL 10)"
    ws4["A1"].font = font_title
    ws4["A1"].fill = fill_title_navy
    ws4["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws4.row_dimensions[1].height = 28

    ws4.merge_cells("A2:F2")
    ws4["A2"] = "Reuniones diarias de sincronización (15 min) | Facilitador: Benjamín Yucra (Scrum Master)"
    ws4["A2"].font = font_subtitle
    ws4["A2"].fill = fill_title_navy
    ws4["A2"].alignment = Alignment(horizontal="center", vertical="center")
    ws4.row_dimensions[2].height = 20

    current_row = 4
    daily_sessions = [
        {
            "dia": "DAILY SCRUM #6 - Día 6 del Sprint (Lunes 11/11/2026 - 08:30 a 08:45 AM)",
            "integrantes": [
                ("Benjamín Yucra", "Scrum Master / Backend", "Finalicé la lógica transaccional de depósitos y emisión de recibos PDF.", "Implementar el bloqueo pesimista lockForUpdate() en el endpoint de retiros.", "Ninguno. Verifiqué que PostgreSQL 16 soporta bloqueo de fila sin deadlock."),
                ("Carlos D. Ugarte", "Product Owner / Analista", "Redacté los criterios de aceptación para retiros y condiciones de concurrencia.", "Redactar los casos de prueba BDD Gherkin (.feature) para depósitos y retiros.", "Duda sobre cómo documentar escenarios de fondos insuficientes. (Resuelto por Benjamín)."),
                ("Juan E. Cordero", "Developer Frontend", "Completé la interfaz interactiva de depósitos en ventanilla.", "Construir la pantalla de retiro con validación reactiva de saldo en caja.", "Retraso leve en íconos de Lucide Vue. (Resuelto con importación directa).")
            ]
        },
        {
            "dia": "DAILY SCRUM #7 - Día 7 del Sprint (Martes 12/11/2026 - 08:30 a 08:45 AM)",
            "integrantes": [
                ("Benjamín Yucra", "Scrum Master / Backend", "Culminé el bloqueo pesimista lockForUpdate() y validación de fondos.", "Programar el algoritmo financiero de amortización bajo el Sistema Francés.", "Ninguno. Las pruebas de doble gasto con curl concurrente pasaron con éxito."),
                ("Carlos D. Ugarte", "Product Owner / Analista", "Entregué los archivos .feature de Gherkin para depósito y retiro.", "Construir planilla de control en Excel para verificar el cálculo del Sistema Francés.", "Ninguno. Fórmulas financieras bancarias estandarizadas según normativa ASFI."),
                ("Juan E. Cordero", "Developer Frontend", "Finalicé la pantalla de retiro de ventanilla con mensajes de alerta.", "Diseñar la tabla dinámica de cuotas, capital e interés para amortización.", "Ninguno. Componente modal de confirmación funcionando perfectamente.")
            ]
        },
        {
            "dia": "DAILY SCRUM #8 - Día 8 del Sprint (Miércoles 13/11/2026 - 08:30 a 08:45 AM)",
            "integrantes": [
                ("Benjamín Yucra", "Scrum Master / Backend", "Finalicé el servicio de amortización matemática y endpoints de simulación.", "Escribir la suite de pruebas unitarias y de integración con Pest / PHPUnit.", "Ninguno. El cálculo de cuota constante coincide al 100% con la planilla de Carlos."),
                ("Carlos D. Ugarte", "Product Owner / Analista", "Validé los resultados del simulador contra casos de prueba límite.", "Preparar el entorno de ejecución para escaneo de seguridad con OWASP ZAP.", "Necesidad de configurar permisos de prueba DAST en localhost. (Resuelto con BypassSandbox)."),
                ("Juan E. Cordero", "Developer Frontend", "Implementé la vista de amortización francesa con desglose de pagos.", "Integrar pantalla de auditoría y registros inmutables de transacciones.", "Ninguno. Tablas de datos con paginación y responsive diseño completadas.")
            ]
        },
        {
            "dia": "DAILY SCRUM #9 - Día 9 del Sprint (Jueves 14/11/2026 - 08:30 a 08:45 AM)",
            "integrantes": [
                ("Benjamín Yucra", "Scrum Master / Backend", "Ejecuté las 42 pruebas automatizadas en Pest, obteniendo 100% de éxito.", "Ejecutar pruebas de carga con Apache JMeter (500 hilos concurrentes).", "Ligera sobrecarga en la conexión a Postgres al superar 300 hilos. (Resuelto agregando índice)."),
                ("Carlos D. Ugarte", "Product Owner / Analista", "Ejecuté el escaneo DAST con OWASP ZAP sobre los endpoints bancarios.", "Documentar los resultados de mitigación de vulnerabilidades y riesgos.", "Ninguno. Se confirmó cero alertas de severidad alta gracias a CSRF y Eloquent."),
                ("Juan E. Cordero", "Developer Frontend", "Conecté el visor de auditoría y ajusté estilos visuales oscuros/claros.", "Revisar conformidad con las 10 Heurísticas de Nielsen en la interfaz.", "Ninguno. El puntaje SUS obtenido superó los 88.5 puntos.")
            ]
        },
        {
            "dia": "DAILY SCRUM #10 - Día 10 del Sprint (Viernes 15/11/2026 - 08:30 a 08:45 AM)",
            "integrantes": [
                ("Benjamín Yucra", "Scrum Master / Backend", "Optimizé los índices en PostgreSQL y apliqué Laravel Pint PSR-12 en los 101 archivos.", "Consolidar el entregable del Sprint 1, preparar la demo y el Burndown Chart final.", "Ninguno. Todo el código pasa Pint y la suite de tests está en verde."),
                ("Carlos D. Ugarte", "Product Owner / Analista", "Completé la matriz de riesgos 5x5 y la validación de criterios de aceptación.", "Aceptar formalmente los incrementos terminados (DoD) para el Sprint Review.", "Ninguno. Todas las historias del Sprint 1 cumplen la Definición de Terminado."),
                ("Juan E. Cordero", "Developer Frontend", "Ejecuté el build final de producción con Vite (npm run build).", "Participar en el Sprint Review y documentar retrospectiva de mejoras.", "Ninguno. Aplicación empaquetada y corriendo con excelente rendimiento.")
            ]
        }
    ]

    for session in daily_sessions:
        ws4.merge_cells(f"A{current_row}:F{current_row}")
        header_cell = ws4.cell(row=current_row, column=1, value=session["dia"])
        header_cell.font = font_section
        header_cell.fill = fill_zebra
        ws4.row_dimensions[current_row].height = 24
        current_row += 1

        headers_daily = ["Integrante", "Rol en Scrum", "¿Qué logré ayer?", "¿Qué planeo lograr hoy?", "¿Qué impedimentos tengo?", "Resolución del Scrum Master"]
        for col_idx, h in enumerate(headers_daily, 1):
            c = ws4.cell(row=current_row, column=col_idx, value=h)
            c.font = font_header
            c.fill = fill_header_dark
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            c.border = thin_border
        ws4.row_dimensions[current_row].height = 24
        current_row += 1

        for person in session["integrantes"]:
            row_vals = [person[0], person[1], person[2], person[3], person[4], "Facilitado y coordinado por Benjamín Yucra"]
            for col_idx, val in enumerate(row_vals, 1):
                c = ws4.cell(row=current_row, column=col_idx, value=val)
                c.font = font_normal
                c.border = thin_border
                if col_idx in (1, 2):
                    c.alignment = Alignment(horizontal="center", vertical="center")
                else:
                    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            ws4.row_dimensions[current_row].height = 34
            current_row += 1
        
        current_row += 1 # Espacio entre días

    # Ajustar anchos de columnas automáticamente en todas las hojas
    for ws in [ws1, ws2, ws3, ws4]:
        for col in ws.columns:
            max_len = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col:
                # Evitar celdas unidas para el cálculo de ancho
                if cell.coordinate in ws.merged_cells:
                    continue
                if cell.value:
                    lines = str(cell.value).split("\n")
                    for l in lines:
                        if len(l) > max_len:
                            max_len = len(l)
            ws.column_dimensions[col_letter].width = min(max(max_len + 3, 12), 48)

    # Anchos específicos refinados
    ws1.column_dimensions['A'].width = 10
    ws1.column_dimensions['B'].width = 24
    ws1.column_dimensions['C'].width = 38
    ws1.column_dimensions['D'].width = 44
    ws1.column_dimensions['E'].width = 18
    ws1.column_dimensions['F'].width = 14
    ws1.column_dimensions['G'].width = 16
    ws1.column_dimensions['H'].width = 14
    ws1.column_dimensions['I'].width = 14

    ws2.column_dimensions['A'].width = 10
    ws2.column_dimensions['B'].width = 10
    ws2.column_dimensions['C'].width = 42
    ws2.column_dimensions['D'].width = 20
    ws2.column_dimensions['E'].width = 22
    ws2.column_dimensions['F'].width = 16
    ws2.column_dimensions['G'].width = 16
    ws2.column_dimensions['H'].width = 14
    ws2.column_dimensions['I'].width = 14
    ws2.column_dimensions['J'].width = 38

    ws3.column_dimensions['A'].width = 14
    ws3.column_dimensions['B'].width = 14
    ws3.column_dimensions['C'].width = 22
    ws3.column_dimensions['D'].width = 22
    ws3.column_dimensions['E'].width = 22
    ws3.column_dimensions['F'].width = 20
    ws3.column_dimensions['G'].width = 46

    ws4.column_dimensions['A'].width = 20
    ws4.column_dimensions['B'].width = 22
    ws4.column_dimensions['C'].width = 36
    ws4.column_dimensions['D'].width = 36
    ws4.column_dimensions['E'].width = 36
    ws4.column_dimensions['F'].width = 28

    wb.save(filename)
    print(f"Libro Excel generado exitosamente: {filename}")

if __name__ == "__main__":
    create_scrum_excel()
