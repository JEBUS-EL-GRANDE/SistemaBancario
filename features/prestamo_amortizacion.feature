# language: es
Característica: Evaluación y Amortización de Préstamos Bancarios
  Como Oficial de Crédito
  Quiero simular y evaluar solicitudes de préstamo
  Para asegurar que las cuotas no superen el 40% del ingreso mensual del cliente

  Antecedentes:
    Dado que el cliente tiene un ingreso mensual verificado de Bs. 5,000.00
    Y su capacidad de pago máxima admisible es de Bs. 2,000.00 (40% de su ingreso)

  Escenario: Aprobación y cálculo con Sistema Francés (Cuota Fija)
    Cuando el oficial simula un préstamo de Bs. 10,000.00 a 12 meses con tasa anual del 12%
    Entonces el sistema debe calcular una cuota mensual fija de Bs. 888.49
    Y la relación Cuota/Ingreso debe ser de 17.77%
    Y el sistema debe marcar el préstamo como "Aprobado por Capacidad de Pago"

  Escenario: Rechazo por sobreendeudamiento
    Cuando el oficial simula un préstamo de Bs. 50,000.00 a 12 meses con cuota calculada de Bs. 4,442.44
    Entonces el sistema debe detectar que la cuota supera el 40% del ingreso mensual
    Y debe rechazar automáticamente la solicitud con estado "Rechazado por Sobreendeudamiento"
    Y debe impedir el desembolso de fondos en la cuenta del cliente
