# language: es
Característica: Retiro de Fondos con Autenticación Biométrica WebAuthn
  Como Cliente Titular en Ventanilla
  Quiero autenticar mi identidad mediante huella dactilar FIDO2
  Para retirar efectivo de mi cuenta con garantía de no-repudio

  Antecedentes:
    Dado que el cliente "Juan Pérez" tiene su huella registrada en el sistema
    Y posee la cuenta "1000000001" con saldo disponible de Bs. 2,000.00
    Y no ha realizado retiros previos en el día de hoy (Cupo: Bs. 10,000.00)

  Escenario: Retiro exitoso con validación biométrica y cupo diario
    Cuando el cliente coloca su huella en el sensor biométrico
    Y el sistema valida la firma criptográfica con la clave pública almacenada
    Y el cajero solicita un retiro de Bs. 500.00
    Entonces el sistema debe debitar Bs. 500.00 del saldo disponible
    Y el nuevo saldo de la cuenta debe ser Bs. 1,500.00
    Y el cupo diario disponible debe reducirse a Bs. 9,500.00
    Y se debe registrar el retiro con flag de autorización biométrica "TRUE"

  Escenario: Rechazo por fondos insuficientes
    Cuando el cajero solicita un retiro de Bs. 2,500.00
    Entonces el sistema debe rechazar la transacción antes de debitar
    Y debe mostrar la alerta "Fondos insuficientes en la cuenta"
    Y el saldo debe permanecer inalterado en Bs. 2,000.00

  Escenario: Rechazo por superación del límite diario institucional
    Dado que el cliente ya retiró Bs. 9,500.00 en el día de hoy
    Cuando el cajero solicita un retiro de Bs. 1,000.00
    Entonces el sistema debe denegar la operación
    Y debe notificar "El monto solicitado supera el límite diario disponible de Bs. 500.00"
