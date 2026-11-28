# language: es
Característica: Depósito de Fondos en Ventanilla Bancaria
  Como Cajero de Ventanilla
  Quiero registrar un depósito en efectivo para una cuenta activa
  Para incrementar de forma atómica y segura el saldo disponible del cliente

  Antecedentes:
    Dado que el cajero ha iniciado sesión en el banco "Banco Unión"
    Y la cuenta con número "1000000001" existe y está en estado "ACTIVA"
    Y el saldo inicial de la cuenta es de Bs. 500.00

  Escenario: Depósito exitoso en ventanilla con emisión de papeleta contable
    Cuando el cajero registra un depósito de Bs. 150.00 con glosa "Abono en efectivo"
    Entonces el sistema debe aplicar un bloqueo pesimista en la base de datos
    Y el nuevo saldo disponible de la cuenta debe ser Bs. 650.00
    Y se debe generar un comprobante con código de hash transaccional
    Y se debe registrar un asiento en la bitácora forense de auditoría

  Escenario: Rechazo de depósito en cuenta inactiva o bloqueada
    Dado que la cuenta con número "1000000002" está en estado "BLOQUEADA"
    Cuando el cajero intenta registrar un depósito de Bs. 100.00
    Entonces el sistema debe rechazar la operación con código HTTP 422
    Y debe mostrar el mensaje "No se pueden realizar depósitos en una cuenta inactiva"
    Y el saldo de la cuenta no debe modificarse
