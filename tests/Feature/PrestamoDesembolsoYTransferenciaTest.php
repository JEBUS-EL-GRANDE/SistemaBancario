<?php

use App\Models\Banco;
use App\Models\Cliente;
use App\Models\Cuenta;
use App\Models\Movimiento;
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
