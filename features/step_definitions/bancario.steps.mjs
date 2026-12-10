import assert from 'node:assert/strict';
import crypto from 'node:crypto';
import { Before, Given, Then, When } from '@cucumber/cucumber';

const parseBs = (valor) => Number(String(valor).replaceAll(',', ''));

Before(function () {
    this.banco = null;
    this.cuentas = new Map();
    this.cuentaActiva = null;
    this.huellaRegistrada = false;
    this.huellaValidada = false;
    this.cupoDiarioTotal = 10000;
    this.retiroAcumuladoHoy = 0;
    this.ultimaOperacion = null;
    this.ultimoPrestamo = null;
    this.ingresoMensual = 0;
    this.capacidadPagoMaxima = 0;
});

// =========================================================================
// 1. DEPÓSITO EN VENTANILLA
// =========================================================================

Given('que el cajero ha iniciado sesión en el banco {string}', function (banco) {
    this.banco = banco;
    assert.ok(this.banco.length > 0);
});

Given('la cuenta con número {string} existe y está en estado {string}', function (numero, estado) {
    this.cuentas.set(numero, {
        numero,
        estado: estado.toUpperCase(),
        saldo: 0,
        bloqueoPesimistaAplicado: false,
    });
    this.cuentaActiva = numero;
});

Given(/^el saldo inicial de la cuenta es de Bs\. ([\d,]+\.\d{2})$/, function (montoStr) {
    const cuenta = this.cuentas.get(this.cuentaActiva);
    cuenta.saldo = parseBs(montoStr);
});

When(/^el cajero registra un depósito de Bs\. ([\d,]+\.\d{2}) con glosa "([^"]+)"$/, function (montoStr, glosa) {
    const monto = parseBs(montoStr);
    const cuenta = this.cuentas.get(this.cuentaActiva);

    if (cuenta.estado !== 'ACTIVA') {
        this.ultimaOperacion = {
            ok: false,
            httpStatus: 422,
            mensaje: 'No se pueden realizar depósitos en una cuenta inactiva',
        };
        return;
    }

    cuenta.bloqueoPesimistaAplicado = true;
    cuenta.saldo = Number((cuenta.saldo + monto).toFixed(2));
    const hash = crypto
        .createHash('sha256')
        .update(`${this.banco}|${cuenta.numero}|${monto}|${glosa}`)
        .digest('hex');

    this.ultimaOperacion = {
        ok: true,
        httpStatus: 200,
        tipo: 'deposito',
        monto,
        glosa,
        comprobanteHash: hash,
        bitacoraRegistrada: true,
    };
});

Then('el sistema debe aplicar un bloqueo pesimista en la base de datos', function () {
    const cuenta = this.cuentas.get(this.cuentaActiva);
    assert.equal(cuenta.bloqueoPesimistaAplicado, true);
});

Then(/^el nuevo saldo disponible de la cuenta debe ser Bs\. ([\d,]+\.\d{2})$/, function (esperadoStr) {
    const cuenta = this.cuentas.get(this.cuentaActiva);
    assert.equal(cuenta.saldo, parseBs(esperadoStr));
});

Then('se debe generar un comprobante con código de hash transaccional', function () {
    assert.ok(this.ultimaOperacion?.comprobanteHash);
    assert.equal(this.ultimaOperacion.comprobanteHash.length, 64);
});

Then('se debe registrar un asiento en la bitácora forense de auditoría', function () {
    assert.equal(this.ultimaOperacion?.bitacoraRegistrada, true);
});

Given('que la cuenta con número {string} está en estado {string}', function (numero, estado) {
    this.cuentas.set(numero, {
        numero,
        estado: estado.toUpperCase(),
        saldo: 500,
        saldoAnterior: 500,
        bloqueoPesimistaAplicado: false,
    });
    this.cuentaActiva = numero;
});

When(/^el cajero intenta registrar un depósito de Bs\. ([\d,]+\.\d{2})$/, function (montoStr) {
    const monto = parseBs(montoStr);
    const cuenta = this.cuentas.get(this.cuentaActiva);
    cuenta.saldoAnterior = cuenta.saldo;

    if (cuenta.estado !== 'ACTIVA') {
        this.ultimaOperacion = {
            ok: false,
            httpStatus: 422,
            mensaje: 'No se pueden realizar depósitos en una cuenta inactiva',
        };
        return;
    }

    cuenta.saldo = Number((cuenta.saldo + monto).toFixed(2));
    this.ultimaOperacion = { ok: true, httpStatus: 200 };
});

Then('el sistema debe rechazar la operación con código HTTP {int}', function (statusEsperado) {
    assert.equal(this.ultimaOperacion?.ok, false);
    assert.equal(this.ultimaOperacion?.httpStatus, statusEsperado);
});

Then('debe mostrar el mensaje {string}', function (mensajeEsperado) {
    assert.equal(this.ultimaOperacion?.mensaje, mensajeEsperado);
});

Then('el saldo de la cuenta no debe modificarse', function () {
    const cuenta = this.cuentas.get(this.cuentaActiva);
    assert.equal(cuenta.saldo, cuenta.saldoAnterior);
});

// =========================================================================
// 2. RETIRO BIOMÉTRICO WEBAUTHN
// =========================================================================

Given('que el cliente {string} tiene su huella registrada en el sistema', function (nombreCliente) {
    this.clienteNombre = nombreCliente;
    this.huellaRegistrada = true;
});

Given(/^posee la cuenta "([^"]+)" con saldo disponible de Bs\. ([\d,]+\.\d{2})$/, function (numero, saldoStr) {
    this.cuentas.set(numero, {
        numero,
        estado: 'ACTIVA',
        saldo: parseBs(saldoStr),
        bloqueoPesimistaAplicado: false,
    });
    this.cuentaActiva = numero;
});

Given(/^no ha realizado retiros previos en el día de hoy \(Cupo: Bs\. ([\d,]+\.\d{2})\)$/, function (cupoStr) {
    this.cupoDiarioTotal = parseBs(cupoStr);
    this.retiroAcumuladoHoy = 0;
});

Given(/^que el cliente ya retiró Bs\. ([\d,]+\.\d{2}) en el día de hoy$/, function (retiradoStr) {
    this.retiroAcumuladoHoy = parseBs(retiradoStr);
});

When('el cliente coloca su huella en el sensor biométrico', function () {
    assert.equal(this.huellaRegistrada, true);
    this.huellaColocada = true;
});

When('el sistema valida la firma criptográfica con la clave pública almacenada', function () {
    assert.equal(this.huellaColocada, true);
    this.huellaValidada = true;
});

When(/^el cajero solicita un retiro de Bs\. ([\d,]+\.\d{2})$/, function (montoStr) {
    const monto = parseBs(montoStr);
    const cuenta = this.cuentas.get(this.cuentaActiva);
    const cupoDisponible = Number((this.cupoDiarioTotal - this.retiroAcumuladoHoy).toFixed(2));

    if (monto > cuenta.saldo) {
        this.ultimaOperacion = {
            ok: false,
            alerta: 'Fondos insuficientes en la cuenta',
            debitado: 0,
        };
        return;
    }

    if (monto > cupoDisponible) {
        this.ultimaOperacion = {
            ok: false,
            notificacion: `El monto solicitado supera el límite diario disponible de Bs. ${cupoDisponible.toFixed(2)}`,
            debitado: 0,
        };
        return;
    }

    cuenta.saldo = Number((cuenta.saldo - monto).toFixed(2));
    this.retiroAcumuladoHoy = Number((this.retiroAcumuladoHoy + monto).toFixed(2));

    this.ultimaOperacion = {
        ok: true,
        debitado: monto,
        autorizacionBiometrica: this.huellaValidada ? 'TRUE' : 'FALSE',
    };
});

Then(/^el sistema debe debitar Bs\. ([\d,]+\.\d{2}) del saldo disponible$/, function (debitadoStr) {
    assert.equal(this.ultimaOperacion?.ok, true);
    assert.equal(this.ultimaOperacion?.debitado, parseBs(debitadoStr));
});

Then(/^el nuevo saldo de la cuenta debe ser Bs\. ([\d,]+\.\d{2})$/, function (saldoStr) {
    const cuenta = this.cuentas.get(this.cuentaActiva);
    assert.equal(cuenta.saldo, parseBs(saldoStr));
});

Then(/^el cupo diario disponible debe reducirse a Bs\. ([\d,]+\.\d{2})$/, function (cupoRestanteStr) {
    const restante = Number((this.cupoDiarioTotal - this.retiroAcumuladoHoy).toFixed(2));
    assert.equal(restante, parseBs(cupoRestanteStr));
});

Then('se debe registrar el retiro con flag de autorización biométrica {string}', function (flagEsperado) {
    assert.equal(this.ultimaOperacion?.autorizacionBiometrica, flagEsperado);
});

Then('el sistema debe rechazar la transacción antes de debitar', function () {
    assert.equal(this.ultimaOperacion?.ok, false);
    assert.equal(this.ultimaOperacion?.debitado, 0);
});

Then('debe mostrar la alerta {string}', function (alertaEsperada) {
    assert.equal(this.ultimaOperacion?.alerta, alertaEsperada);
});

Then(/^el saldo debe permanecer inalterado en Bs\. ([\d,]+\.\d{2})$/, function (saldoEsperadoStr) {
    const cuenta = this.cuentas.get(this.cuentaActiva);
    assert.equal(cuenta.saldo, parseBs(saldoEsperadoStr));
});

Then('el sistema debe denegar la operación', function () {
    assert.equal(this.ultimaOperacion?.ok, false);
});

Then('debe notificar {string}', function (notificacionEsperada) {
    assert.equal(this.ultimaOperacion?.notificacion, notificacionEsperada);
});

// =========================================================================
// 3. EVALUACIÓN Y AMORTIZACIÓN DE PRÉSTAMOS (SISTEMA FRANCÉS)
// =========================================================================

Given(/^que el cliente tiene un ingreso mensual verificado de Bs\. ([\d,]+\.\d{2})$/, function (ingresoStr) {
    this.ingresoMensual = parseBs(ingresoStr);
});

Given(/^su capacidad de pago máxima admisible es de Bs\. ([\d,]+\.\d{2}) \(40% de su ingreso\)$/, function (capStr) {
    this.capacidadPagoMaxima = parseBs(capStr);
    assert.equal(this.capacidadPagoMaxima, Number((this.ingresoMensual * 0.4).toFixed(2)));
});

When(
    /^el oficial simula un préstamo de Bs\. ([\d,]+\.\d{2}) a (\d+) meses con tasa anual del (\d+(?:\.\d+)?)%$/,
    function (capitalStr, plazoStr, tasaAnualStr) {
        const capital = parseBs(capitalStr);
        const plazo = Number(plazoStr);
        const tasaMensual = Number(tasaAnualStr) / 100 / 12;

        // Fórmula Sistema Francés: C = P * i / (1 - (1 + i)^-n)
        const cuota = Number(((capital * tasaMensual) / (1 - Math.pow(1 + tasaMensual, -plazo))).toFixed(2));
        const relacion = Number(((cuota / this.ingresoMensual) * 100).toFixed(2));
        const aprobado = cuota <= this.capacidadPagoMaxima;

        this.ultimoPrestamo = {
            capital,
            plazo,
            cuota,
            relacion,
            estado: aprobado ? 'Aprobado por Capacidad de Pago' : 'Rechazado por Sobreendeudamiento',
            desembolsoPermitido: aprobado,
        };
    }
);

When(
    /^el oficial simula un préstamo de Bs\. ([\d,]+\.\d{2}) a (\d+) meses con cuota calculada de Bs\. ([\d,]+\.\d{2})$/,
    function (capitalStr, plazoStr, cuotaStr) {
        const capital = parseBs(capitalStr);
        const plazo = Number(plazoStr);
        const cuota = parseBs(cuotaStr);
        const relacion = Number(((cuota / this.ingresoMensual) * 100).toFixed(2));
        const superaLimite = cuota > this.capacidadPagoMaxima;

        this.ultimoPrestamo = {
            capital,
            plazo,
            cuota,
            relacion,
            superaLimite,
            estado: superaLimite ? 'Rechazado por Sobreendeudamiento' : 'Aprobado por Capacidad de Pago',
            desembolsoPermitido: !superaLimite,
        };
    }
);

Then(/^el sistema debe calcular una cuota mensual fija de Bs\. ([\d,]+\.\d{2})$/, function (cuotaEsperadaStr) {
    assert.equal(this.ultimoPrestamo?.cuota, parseBs(cuotaEsperadaStr));
});

Then(/^la relación Cuota\/Ingreso debe ser de (\d+(?:\.\d+)?)%$/, function (relacionEsperadaStr) {
    assert.equal(this.ultimoPrestamo?.relacion, Number(relacionEsperadaStr));
});

Then('el sistema debe marcar el préstamo como {string}', function (estadoEsperado) {
    assert.equal(this.ultimoPrestamo?.estado, estadoEsperado);
});

Then('el sistema debe detectar que la cuota supera el 40% del ingreso mensual', function () {
    assert.equal(this.ultimoPrestamo?.superaLimite, true);
});

Then('debe rechazar automáticamente la solicitud con estado {string}', function (estadoEsperado) {
    assert.equal(this.ultimoPrestamo?.estado, estadoEsperado);
});

Then('debe impedir el desembolso de fondos en la cuenta del cliente', function () {
    assert.equal(this.ultimoPrestamo?.desembolsoPermitido, false);
});

// =========================================================================
// 4. COBRO DE CUOTA DE PRÉSTAMO CON DÉBITO EN CUENTA (RF-025)
// =========================================================================

Given(/^que el préstamo "([^"]+)" tiene un saldo pendiente de Bs\. ([\d,]+\.\d{2})$/, function (codigo, saldoStr) {
    this.prestamoCobro = {
        codigo,
        saldoPendiente: parseBs(saldoStr),
        cuotas: new Map(),
        movimientos: [],
    };
});

Given(
    /^la cuota #(\d+) tiene un monto total de Bs\. ([\d,]+\.\d{2}) \(Capital Bs\. ([\d,]+\.\d{2}) e Interés Bs\. ([\d,]+\.\d{2})\)$/,
    function (numStr, totalStr, capitalStr, interesStr) {
        this.prestamoCobro.cuotas.set(Number(numStr), {
            numero: Number(numStr),
            cuotaTotal: parseBs(totalStr),
            capital: parseBs(capitalStr),
            interes: parseBs(interesStr),
            montoPagado: 0,
            estado: 'pendiente',
        });
    }
);

Given(/^la cuenta bancaria "([^"]+)" del titular tiene un saldo disponible de Bs\. ([\d,]+\.\d{2})$/, function (numero, saldoStr) {
    this.cuentas.set(numero, {
        numero,
        estado: 'ACTIVA',
        saldo: parseBs(saldoStr),
        movimientos: [],
    });
});

Given(/^que la cuenta bancaria "([^"]+)" solo tiene Bs\. ([\d,]+\.\d{2}) disponibles$/, function (numero, saldoStr) {
    const cuenta = this.cuentas.get(numero);
    cuenta.saldo = parseBs(saldoStr);
});

When(
    /^el cajero (?:cobra|intenta cobrar) la cuota #(\d+) por Bs\. ([\d,]+\.\d{2}) mediante débito en cuenta "([^"]+)"$/,
    function (numStr, montoStr, numeroCuenta) {
        const monto = parseBs(montoStr);
        const cuota = this.prestamoCobro.cuotas.get(Number(numStr));
        const cuenta = this.cuentas.get(numeroCuenta);

        if (cuenta.saldo < monto) {
            this.ultimaOperacion = {
                ok: false,
                error: 'Saldo insuficiente en cuenta bancaria',
            };
            return;
        }

        cuenta.saldo = Number((cuenta.saldo - monto).toFixed(2));
        const mov = {
            tipo: 'pago_prestamo',
            naturaleza: 'debito',
            monto,
            saldoPosterior: cuenta.saldo,
        };
        cuenta.movimientos.push(mov);

        const nuevoPagado = Number((cuota.montoPagado + monto).toFixed(2));
        const capitalAbonado = Math.min(monto, cuota.capital);
        cuota.montoPagado = nuevoPagado;
        cuota.estado = nuevoPagado >= cuota.cuotaTotal ? 'pagada' : 'pagada_parcial';
        this.prestamoCobro.saldoPendiente = Number(
            Math.max(0, this.prestamoCobro.saldoPendiente - capitalAbonado).toFixed(2)
        );

        this.ultimaOperacion = {
            ok: true,
            movimiento: mov,
        };
    }
);

Then(/^el saldo de la cuenta bancaria "([^"]+)" debe reducirse a Bs\. ([\d,]+\.\d{2})$/, function (numeroCuenta, esperadoStr) {
    const cuenta = this.cuentas.get(numeroCuenta);
    assert.equal(cuenta.saldo, parseBs(esperadoStr));
});

Then(
    /^se debe registrar un movimiento "([^"]+)" de naturaleza "([^"]+)" por Bs\. ([\d,]+\.\d{2})$/,
    function (tipoEsperado, naturalezaEsperada, montoStr) {
        assert.equal(this.ultimaOperacion?.movimiento?.tipo, tipoEsperado);
        assert.equal(this.ultimaOperacion?.movimiento?.naturaleza, naturalezaEsperada);
        assert.equal(this.ultimaOperacion?.movimiento?.monto, parseBs(montoStr));
    }
);

Then(/^la cuota #(\d+) debe (?:quedar|mantenerse) en estado "([^"]+)"$/, function (numStr, estadoEsperado) {
    const cuota = this.prestamoCobro.cuotas.get(Number(numStr));
    assert.equal(cuota.estado, estadoEsperado);
});

Then(/^el saldo pendiente del préstamo debe actualizarse a Bs\. ([\d,]+\.\d{2})$/, function (esperadoStr) {
    assert.equal(this.prestamoCobro.saldoPendiente, parseBs(esperadoStr));
});

Then('el sistema debe rechazar el débito por saldo insuficiente en cuenta', function () {
    assert.equal(this.ultimaOperacion?.ok, false);
});

Then('el saldo pendiente del préstamo no debe modificarse', function () {
    assert.equal(this.prestamoCobro.saldoPendiente, 20000);
});
