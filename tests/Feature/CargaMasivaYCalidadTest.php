<?php

use App\Models\Banco;
use App\Models\Cliente;
use App\Models\User;
use Database\Seeders\CargaMasivaClientesSeeder;

test('VOLUMEN: el sistema soporta la carga masiva de más de 1,000 clientes con paginación rápida y aislamiento multi-banco', function () {
    $bancoUnion = Banco::create([
        'nombre' => 'Banco Unión',
        'codigo' => 'BUN',
        'sigla' => 'BUN S.A.',
        'color_primario' => '#047857',
        'estado' => 'activo',
    ]);

    $bancoMercantil = Banco::create([
        'nombre' => 'Banco Mercantil Santa Cruz',
        'codigo' => 'BMSC',
        'sigla' => 'BMSC',
        'color_primario' => '#1E3A8A',
        'estado' => 'activo',
    ]);

    $adminBun = User::factory()->create([
        'banco_id' => $bancoUnion->id,
        'rol' => 'administrador',
        'estado' => 'activo',
    ]);

    $adminBmsc = User::factory()->create([
        'banco_id' => $bancoMercantil->id,
        'rol' => 'administrador',
        'estado' => 'activo',
    ]);

    // Ejecutar carga masiva real de 1,200 clientes y 1,200 cuentas
    $this->seed(CargaMasivaClientesSeeder::class);

    expect(Cliente::sinFiltroBanco()->count())->toBeGreaterThanOrEqual(1200);

    // Verificar rendimiento de listado paginado bajo carga > 1,000 registros
    $inicio = microtime(true);
    $response = $this->actingAs($adminBun)->get(route('clientes.index'));
    $duracionMs = (microtime(true) - $inicio) * 1000;

    $response->assertOk();
    expect($duracionMs)->toBeLessThan(2000);

    // Verificar que la búsqueda con +1,000 registros NO filtra clientes de otro banco
    $searchResponse = $this->actingAs($adminBun)->get(route('clientes.index', ['search' => 'BMSC']));
    $searchResponse->assertOk();
    $props = $searchResponse->viewData('page')['props'];
    expect($props['clientes']['total'])->toBe(0);

    // Verificar que el admin de BMSC sí ve sus 600 clientes propios
    $bmscResponse = $this->actingAs($adminBmsc)->get(route('clientes.index'));
    $bmscResponse->assertOk();
    $bmscProps = $bmscResponse->viewData('page')['props'];
    expect($bmscProps['clientes']['total'])->toBe(600);
});
