<?php

use App\Models\Cliente;
use App\Models\Cuenta;
use App\Models\Prestamo;
use App\Models\User;

test('HU-005: un cajero puede procesar un depósito en ventanilla acreditando fondos de forma atómica', function () {
    $cajero = User::factory()->create(['rol' => 'cajero']);

    $cliente = Cliente::create([
        'nombres' => 'Mario',
        'apellidos' => 'Vargas',
        'tipo_documento' => 'ci',
        'numero_documento' => '45678912',
        'email' => 'mario.vargas@test.com',
        'estado' => 'activo',
    ]);

    $cuenta = Cuenta::create([
        'numero_cuenta' => '2000000001',
        'tipo' => 'ahorro',
        'moneda' => 'BOB',
        'saldo' => 1000.00,
        'saldo_contable' => 1000.00,
        'limite_retiro_diario' => 5000.00,
        'estado' => 'activa',
        'cliente_id' => $cliente->id,
    ]);

    $response = $this->actingAs($cajero)->post('/depositos', [
        'numero_cuenta' => $cuenta->numero_cuenta,
        'tipo' => 'efectivo',
        'monto' => 500.00,
        'canal' => 'ventanilla',
        'observacion' => 'Depósito de prueba automatizada JUnit/PHPUnit',
    ]);

    $response->assertSessionHasNoErrors();
    $response->assertRedirect();

    $cuenta->refresh();
    expect($cuenta->saldo)->toEqual(1500.00);
    expect($cuenta->saldo_contable)->toEqual(1500.00);

    $this->assertDatabaseHas('depositos', [
        'cuenta_id' => $cuenta->id,
        'monto' => 500.00,
        'tipo' => 'efectivo',
    ]);
});

test('HU-005: un depósito rechaza montos inválidos o menores a 1 BOB', function () {
    $cajero = User::factory()->create(['rol' => 'cajero']);

    $response = $this->actingAs($cajero)->post('/depositos', [
        'numero_cuenta' => '9999999999',
        'tipo' => 'efectivo',
        'monto' => -50.00,
        'canal' => 'ventanilla',
    ]);

    $response->assertSessionHasErrors(['numero_cuenta', 'monto']);
});

test('HU-006: un retiro con saldo insuficiente es rechazado y previene saldo negativo', function () {
    $cajero = User::factory()->create(['rol' => 'cajero']);

    $cliente = Cliente::create([
        'nombres' => 'Lucía',
        'apellidos' => 'Mendez',
        'tipo_documento' => 'ci',
        'numero_documento' => '98765432',
        'email' => 'lucia.mendez@test.com',
        'estado' => 'activo',
    ]);

    $cuenta = Cuenta::create([
        'numero_cuenta' => '2000000002',
        'tipo' => 'ahorro',
        'moneda' => 'BOB',
        'saldo' => 300.00,
        'saldo_contable' => 300.00,
        'limite_retiro_diario' => 5000.00,
        'estado' => 'activa',
        'cliente_id' => $cliente->id,
    ]);

    // Intento de retirar 500 teniendo solo 300
    $response = $this->actingAs($cajero)->post('/retiros', [
        'numero_cuenta' => $cuenta->numero_cuenta,
        'monto' => 500.00,
        'canal' => 'ventanilla',
        'metodo_autenticacion' => 'identidad',
    ]);

    // El backend aborta con 422 por saldo insuficiente
    $response->assertStatus(422);

    $cuenta->refresh();
    // Saldo inmutable: sigue siendo exactamente 300.00 (sin saldo negativo)
    expect($cuenta->saldo)->toEqual(300.00);

    $this->assertDatabaseMissing('retiros', [
        'cuenta_id' => $cuenta->id,
        'monto' => 500.00,
    ]);
});

test('HU-006: un retiro que supera el límite diario configurado es bloqueado', function () {
    $cajero = User::factory()->create(['rol' => 'cajero']);

    $cliente = Cliente::create([
        'nombres' => 'Pedro',
        'apellidos' => 'Suárez',
        'tipo_documento' => 'ci',
        'numero_documento' => '74185296',
        'email' => 'pedro.suarez@test.com',
        'estado' => 'activo',
    ]);

    $cuenta = Cuenta::create([
        'numero_cuenta' => '2000000003',
        'tipo' => 'ahorro',
        'moneda' => 'BOB',
        'saldo' => 10000.00,
        'saldo_contable' => 10000.00,
        'limite_retiro_diario' => 2000.00,
        'retiro_acumulado_hoy' => 1500.00,
        'fecha_reset_retiro' => now()->toDateString(),
        'estado' => 'activa',
        'cliente_id' => $cliente->id,
    ]);

    // Intenta retirar 1000 teniendo acumulado 1500 con límite 2000 (disponible hoy: 500)
    $response = $this->actingAs($cajero)->post('/retiros', [
        'numero_cuenta' => $cuenta->numero_cuenta,
        'monto' => 1000.00,
        'canal' => 'ventanilla',
        'metodo_autenticacion' => 'identidad',
    ]);

    $response->assertStatus(422);
});

test('HU-008: cálculo de amortización francesa genera cuota fija y evaluación de capacidad crediticia', function () {
    $ejecutivo = User::factory()->create(['rol' => 'ejecutivo_credito']);

    $cliente = Cliente::create([
        'nombres' => 'Raúl',
        'apellidos' => 'Camacho',
        'tipo_documento' => 'ci',
        'numero_documento' => '36925814',
        'email' => 'raul.camacho@test.com',
        'estado' => 'activo',
    ]);

    $cuenta = Cuenta::create([
        'numero_cuenta' => '2000000004',
        'tipo' => 'corriente',
        'moneda' => 'BOB',
        'saldo' => 0.00,
        'saldo_contable' => 0.00,
        'limite_retiro_diario' => 10000.00,
        'estado' => 'activa',
        'cliente_id' => $cliente->id,
    ]);

    // Solicitud: Bs. 10,000 al 12% anual a 12 meses
    $response = $this->actingAs($ejecutivo)->post('/prestamos', [
        'cliente_id' => $cliente->id,
        'cuenta_desembolso_id' => $cuenta->id,
        'tipo' => 'personal',
        'monto_solicitado' => 10000.00,
        'tasa_interes' => 12.00,
        'plazo_meses' => 12,
        'destino_credito' => 'Capital de trabajo',
        'ingreso_mensual' => 5000.00,
        'egreso_mensual' => 2000.00, // Ingreso neto = 3000, 40% capacidad = 1200
    ]);

    $response->assertSessionHasNoErrors();
    $response->assertRedirect();

    $prestamo = Prestamo::where('cliente_id', $cliente->id)->first();
    expect($prestamo)->not->toBeNull();
    // La cuota fija mensual para 10,000 al 1% mensual a 12 meses es aprox Bs. 888.49
    expect($prestamo->cuota_mensual)->toBeGreaterThan(880.00);
    expect($prestamo->cuota_mensual)->toBeLessThan(895.00);
    expect($prestamo->capacidad_pago)->toEqual(1200.00);
    expect($prestamo->estado)->toEqual('solicitado');
});
