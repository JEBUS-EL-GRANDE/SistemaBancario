# language: es
Característica: Cobro de Cuota de Préstamo con Débito en Cuenta Bancaria
  Como Cajero de Ventanilla
  Quiero procesar el pago de cuotas debitando la cuenta bancaria del cliente
  Para mantener sincronizados el saldo del préstamo, la cuenta y el extracto de movimientos

  Antecedentes:
    Dado que el préstamo "PRE-IM4HO92R" tiene un saldo pendiente de Bs. 20,000.00
    Y la cuota #1 tiene un monto total de Bs. 941.47 (Capital Bs. 741.47 e Interés Bs. 200.00)
    Y la cuenta bancaria "1004243614" del titular tiene un saldo disponible de Bs. 21,000.00

  Escenario: Pago de cuota mensual con débito exitoso a cuenta bancaria
    Cuando el cajero cobra la cuota #1 por Bs. 941.47 mediante débito en cuenta "1004243614"
    Entonces el saldo de la cuenta bancaria "1004243614" debe reducirse a Bs. 20,058.53
    Y se debe registrar un movimiento "pago_prestamo" de naturaleza "debito" por Bs. 941.47
    Y la cuota #1 debe quedar en estado "pagada"
    Y el saldo pendiente del préstamo debe actualizarse a Bs. 19,258.53

  Escenario: Rechazo de pago por saldo insuficiente en cuenta bancaria
    Dado que la cuenta bancaria "1004243614" solo tiene Bs. 100.00 disponibles
    Cuando el cajero intenta cobrar la cuota #1 por Bs. 941.47 mediante débito en cuenta "1004243614"
    Entonces el sistema debe rechazar el débito por saldo insuficiente en cuenta
    Y la cuota #1 debe mantenerse en estado "pendiente"
    Y el saldo pendiente del préstamo no debe modificarse
