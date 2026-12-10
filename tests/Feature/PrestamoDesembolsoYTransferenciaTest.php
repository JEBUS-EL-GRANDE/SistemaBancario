<?php

use App\Models\Banco;
use App\Models\Cliente;
use App\Models\Cuenta;
use App\Models\CuotaAmortizacion;
use App\Models\Movimiento;
use App\Models\PagoPrestamo;
use App\Models\Prestamo;
use App\Models\User;

test('DESEMBOLSO: un préstamo aprobado puede desembolsarse abonando saldo y registrando movimiento desembolso_prestamo', function () {
    $banco = Banco::create([
        'nombre' => 'Banco Unión',
        'codigo' => 'BUN',
        'color_primario' => '#047857',
        'estado' => 'activo',
    ]);

    $admin = User::factory()->create([
        'banco_id' => $banco->id,
        'rol' => 'administrador',
        'estado' => 'activo',
    ]);

    $cliente = Cliente::create([
        'banco_id' => $banco->id,
        'nombres' => 'Carlos',
        'apellidos' => 'Gomez',
        'tipo_documento' => 'ci',
        'numero_documento' => '65181',
        'email' => 'carlos.gomez@test.com',
        'estado' => 'activo',
    ]);

    $cuenta = Cuenta::create([
        'banco_id' => $banco->id,
        'numero_cuenta' => '1005448624',
        'tipo' => 'ahorro',
        'moneda' => 'BOB',
        'saldo' => 1000.00,
        'saldo_contable' => 1000.00,
        'limite_retiro_diario' => 10000.00,
        'estado' => 'activa',
        'cliente_id' => $cliente->id,
    ]);

    $prestamo = Prestamo::create([
        'banco_id' => $banco->id,
        'codigo' => 'PRE-A7QG3VSN',
        'tipo' => 'hipotecario',
        'monto_solicitado' => 20000.00,
        'monto_aprobado' => 20000.00,
        'tasa_interes' => 12.00,
        'plazo_meses' => 24,
        'cuota_mensual' => 941.47,
        'saldo_pendiente' => 20000.00,
        'estado' => 'aprobado',
        'cliente_id' => $cliente->id,
        'cuenta_desembolso_id' => $cuenta->id,
        'ejecutivo_id' => $admin->id,
    ]);

    $response = $this->actingAs($admin)->post(route('prestamos.desembolsar', $prestamo));

    $response->assertSessionHasNoErrors();
    $response->assertRedirect();
    $response->assertSessionHas('success');

    expect((float) $cuenta->fresh()->saldo)->toBe(21000.00);
    expect((float) $cuenta->fresh()->saldo_contable)->toBe(21000.00);
    expect($prestamo->fresh()->estado)->toBe('al_dia');

    $movimiento = Movimiento::where('transaccion_type', Prestamo::class)
        ->where('transaccion_id', $prestamo->id)
        ->first();

    expect($movimiento)->not->toBeNull();
    expect($movimiento->tipo)->toBe('desembolso_prestamo');
    expect($movimiento->naturaleza)->toBe('credito');
    expect((float) $movimiento->monto)->toBe(20000.00);
    expect((float) $movimiento->saldo_posterior)->toBe(21000.00);
});

test('TRANSFERENCIA: una transferencia vía banca_web registra movimientos de débito y crédito correctamente', function () {
    $banco = Banco::create([
        'nombre' => 'Banco Unión',
        'codigo' => 'BUN',
        'color_primario' => '#047857',
        'estado' => 'activo',
    ]);

    $cajero = User::factory()->create([
        'banco_id' => $banco->id,
        'rol' => 'cajero',
        'estado' => 'activo',
    ]);

    $cliente = Cliente::create([
        'banco_id' => $banco->id,
        'nombres' => 'Ana',
        'apellidos' => 'Torrico',
        'tipo_documento' => 'ci',
        'numero_documento' => '8877665',
        'email' => 'ana.torrico@test.com',
        'estado' => 'activo',
    ]);

    $origen = Cuenta::create([
        'banco_id' => $banco->id,
        'numero_cuenta' => '1000001111',
        'tipo' => 'ahorro',
        'moneda' => 'BOB',
        'saldo' => 5000.00,
        'saldo_contable' => 5000.00,
        'limite_retiro_diario' => 10000.00,
        'estado' => 'activa',
        'cliente_id' => $cliente->id,
    ]);

    $destino = Cuenta::create([
        'banco_id' => $banco->id,
        'numero_cuenta' => '1000002222',
        'tipo' => 'ahorro',
        'moneda' => 'BOB',
        'saldo' => 1000.00,
        'saldo_contable' => 1000.00,
        'limite_retiro_diario' => 10000.00,
        'estado' => 'activa',
        'cliente_id' => $cliente->id,
    ]);

    $response = $this->actingAs($cajero)->post(route('transferencias.store'), [
        'cuenta_origen' => $origen->numero_cuenta,
        'cuenta_destino' => $destino->numero_cuenta,
        'monto' => 1500.00,
        'canal' => 'banca_web',
        'metodo_autenticacion' => 'identidad',
        'motivo' => 'Prueba de transferencia',
    ]);

    $response->assertSessionHasNoErrors();
    $response->assertRedirect();

    expect((float) $origen->fresh()->saldo)->toBe(3500.00);
    expect((float) $destino->fresh()->saldo)->toBe(2500.00);
    expect(Movimiento::where('tipo', 'transferencia_debito')->where('canal', 'banca_web')->count())->toBe(1);
    expect(Movimiento::where('tipo', 'transferencia_credito')->where('canal', 'banca_web')->count())->toBe(1);
});

test('PAGO PRÉSTAMO: pagar cuota con débito en cuenta descuenta saldo, registra movimiento, marca cuota pagada y muestra recibo', function () {
    $banco = Banco::create([
        'nombre' => 'Banco Unión',
        'codigo' => 'BUN',
        'color_primario' => '#047857',
        'estado' => 'activo',
    ]);

    $cajero = User::factory()->create([
        'banco_id' => $banco->id,
        'rol' => 'cajero',
        'estado' => 'activo',
    ]);

    $cliente = Cliente::create([
        'banco_id' => $banco->id,
        'nombres' => 'Aguilas',
        'apellidos' => 'Gomez',
        'tipo_documento' => 'ci',
        'numero_documento' => '12319681',
        'email' => 'aguilas@test.com',
        'estado' => 'activo',
    ]);

    $cuenta = Cuenta::create([
        'banco_id' => $banco->id,
        'numero_cuenta' => '1004243614',
        'tipo' => 'ahorro',
        'moneda' => 'BOB',
        'saldo' => 21000.00,
        'saldo_contable' => 21000.00,
        'limite_retiro_diario' => 10000.00,
        'estado' => 'activa',
        'cliente_id' => $cliente->id,
    ]);

    $prestamo = Prestamo::create([
        'banco_id' => $banco->id,
        'codigo' => 'PRE-IM4HO92R',
        'tipo' => 'personal',
        'monto_solicitado' => 20000.00,
        'monto_aprobado' => 20000.00,
        'tasa_interes' => 12.00,
        'plazo_meses' => 24,
        'cuota_mensual' => 941.47,
        'saldo_pendiente' => 20000.00,
        'estado' => 'al_dia',
        'cliente_id' => $cliente->id,
        'cuenta_desembolso_id' => $cuenta->id,
        'ejecutivo_id' => $cajero->id,
    ]);

    $cuota = CuotaAmortizacion::create([
        'prestamo_id' => $prestamo->id,
        'numero_cuota' => 1,
        'fecha_vencimiento' => now()->addMonth()->toDateString(),
        'cuota_total' => 941.47,
        'capital' => 741.47,
        'interes' => 200.00,
        'saldo_restante' => 19258.53,
        'estado' => 'pendiente',
        'monto_pagado' => 0.00,
    ]);

    $response = $this->actingAs($cajero)->post(route('pagos-prestamo.store'), [
        'prestamo_id' => $prestamo->id,
        'tipo' => 'cuota_mensual',
        'monto' => 941.47,
        'cuota_id' => $cuota->id,
        'metodo_pago' => 'debito_cuenta',
        'cuenta_id' => $cuenta->id,
    ]);

    $pago = PagoPrestamo::where('prestamo_id', $prestamo->id)->first();
    expect($pago)->not->toBeNull();
    $response->assertRedirect(route('pagos-prestamo.show', $pago->id));

    // 1. La cuenta bancaria debe disminuir su saldo y registrar el movimiento
    expect((float) $cuenta->fresh()->saldo)->toBe(20058.53);
    expect((float) $cuenta->fresh()->saldo_contable)->toBe(20058.53);

    $movimiento = Movimiento::where('transaccion_type', PagoPrestamo::class)
        ->where('transaccion_id', $pago->id)
        ->first();
    expect($movimiento)->not->toBeNull();
    expect($movimiento->tipo)->toBe('pago_prestamo');
    expect($movimiento->naturaleza)->toBe('debito');
    expect((float) $movimiento->monto)->toBe(941.47);
    expect((float) $movimiento->saldo_posterior)->toBe(20058.53);

    // 2. La cuota queda pagada y el saldo del préstamo disminuye
    expect($cuota->fresh()->estado)->toBe('pagada');
    expect((float) $cuota->fresh()->monto_pagado)->toBe(941.47);
    expect((float) $prestamo->fresh()->saldo_pendiente)->toBe(19258.53);

    // 3. La vista del recibo (/pagos-prestamo/{id}) carga correctamente con el pago vinculado (sin pantalla negra)
    $showResponse = $this->actingAs($cajero)->get(route('pagos-prestamo.show', $pago->id));
    $showResponse->assertOk();
    $props = $showResponse->viewData('page')['props'];
    expect($props['pago']['id'])->toBe($pago->id);
    expect($props['pago']['referencia'])->toBe($pago->referencia);
    expect($props['pago']['prestamo']['codigo'])->toBe('PRE-IM4HO92R');

    // 4. La vista del préstamo (/prestamos/{id}) incluye el historial de pagos realizados
    $prestamoShow = $this->actingAs($cajero)->get(route('prestamos.show', $prestamo->id));
    $prestamoShow->assertOk();
    $prestamoProps = $prestamoShow->viewData('page')['props'];
    expect($prestamoProps['prestamo']['pagos'])->toHaveCount(1);
});

test('PAGO PRÉSTAMO: rechaza débito en cuenta cuando la cuenta bancaria tiene saldo insuficiente', function () {
    $banco = Banco::create([
        'nombre' => 'Banco Unión',
        'codigo' => 'BUN',
        'color_primario' => '#047857',
        'estado' => 'activo',
    ]);

    $cajero = User::factory()->create([
        'banco_id' => $banco->id,
        'rol' => 'cajero',
        'estado' => 'activo',
    ]);

    $cliente = Cliente::create([
        'banco_id' => $banco->id,
        'nombres' => 'Luis',
        'apellidos' => 'Paz',
        'tipo_documento' => 'ci',
        'numero_documento' => '9988776',
        'email' => 'luis.paz@test.com',
        'estado' => 'activo',
    ]);

    $cuenta = Cuenta::create([
        'banco_id' => $banco->id,
        'numero_cuenta' => '1009998888',
        'tipo' => 'ahorro',
        'moneda' => 'BOB',
        'saldo' => 100.00,
        'saldo_contable' => 100.00,
        'limite_retiro_diario' => 10000.00,
        'estado' => 'activa',
        'cliente_id' => $cliente->id,
    ]);

    $prestamo = Prestamo::create([
        'banco_id' => $banco->id,
        'codigo' => 'PRE-SIN12345',
        'tipo' => 'personal',
        'monto_solicitado' => 5000.00,
        'monto_aprobado' => 5000.00,
        'tasa_interes' => 12.00,
        'plazo_meses' => 12,
        'cuota_mensual' => 444.24,
        'saldo_pendiente' => 5000.00,
        'estado' => 'al_dia',
        'cliente_id' => $cliente->id,
        'cuenta_desembolso_id' => $cuenta->id,
        'ejecutivo_id' => $cajero->id,
    ]);

    $response = $this->actingAs($cajero)->post(route('pagos-prestamo.store'), [
        'prestamo_id' => $prestamo->id,
        'tipo' => 'cuota_mensual',
        'monto' => 444.24,
        'metodo_pago' => 'debito_cuenta',
        'cuenta_id' => $cuenta->id,
    ]);

    $response->assertSessionHasErrors(['cuenta_id']);
    expect((float) $cuenta->fresh()->saldo)->toBe(100.00);
    expect((float) $prestamo->fresh()->saldo_pendiente)->toBe(5000.00);
});
