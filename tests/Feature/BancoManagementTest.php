<?php

use App\Models\Banco;
use App\Models\User;
use Illuminate\Support\Facades\Hash;

test('SUPERADMIN: puede ver el listado de instituciones bancarias', function () {
    $superAdmin = User::factory()->create([
        'rol' => 'administrador',
        'banco_id' => null,
        'estado' => 'activo',
    ]);

    Banco::create([
        'nombre' => 'Banco Unión',
        'codigo' => 'BUN',
        'sigla' => 'BUN S.A.',
        'color_primario' => '#047857',
        'estado' => 'activo',
    ]);

    $response = $this->actingAs($superAdmin)->get(route('bancos.index'));

    $response->assertStatus(200);
});

test('SUPERADMIN: puede registrar una nueva institución bancaria y su administrador inicial', function () {
    $superAdmin = User::factory()->create([
        'rol' => 'administrador',
        'banco_id' => null,
        'estado' => 'activo',
    ]);

    $response = $this->actingAs($superAdmin)->post(route('bancos.store'), [
        'nombre' => 'Banco Nacional de Bolivia',
        'codigo' => 'bnb',
        'sigla' => 'BNB S.A.',
        'color_primario' => '#1E3A8A',
        'nit' => '1020304099',
        'direccion' => 'Av. Camacho #500, La Paz',
        'telefono' => '800-10-7878',
        'estado' => 'activo',
        'crear_admin' => true,
        'admin_name' => 'Andrea',
        'admin_apellidos' => 'Morales Paz',
        'admin_username' => 'admin_bnb',
        'admin_email' => 'admin_bnb@bancosistema.bo',
        'admin_password' => 'AdminBnb@1234',
    ]);

    $response->assertRedirect(route('bancos.index'));
    $response->assertSessionHas('success');

    $banco = Banco::where('codigo', 'BNB')->first();
    expect($banco)->not->toBeNull();
    expect($banco->nombre)->toBe('Banco Nacional de Bolivia');

    $adminBnb = User::where('username', 'admin_bnb')->first();
    expect($adminBnb)->not->toBeNull();
    expect($adminBnb->banco_id)->toBe($banco->id);
    expect($adminBnb->rol)->toBe('administrador');
    expect(Hash::check('AdminBnb@1234', $adminBnb->password))->toBeTrue();
});

test('SUPERADMIN: puede editar una institución bancaria y cambiar su estado', function () {
    $superAdmin = User::factory()->create([
        'rol' => 'administrador',
        'banco_id' => null,
        'estado' => 'activo',
    ]);

    $banco = Banco::create([
        'nombre' => 'Banco Ganadero',
        'codigo' => 'BGAN',
        'sigla' => 'BGAN',
        'color_primario' => '#047857',
        'estado' => 'activo',
    ]);

    $updateResponse = $this->actingAs($superAdmin)->put(route('bancos.update', $banco), [
        'nombre' => 'Banco Ganadero S.A.',
        'codigo' => 'BGAN',
        'sigla' => 'BGAN S.A.',
        'color_primario' => '#0F766E',
        'nit' => '1020309999',
        'direccion' => 'Av. Monseñor Rivero, Santa Cruz',
        'telefono' => '800-10-3999',
        'estado' => 'activo',
    ]);

    $updateResponse->assertRedirect(route('bancos.index'));
    expect($banco->fresh()->nombre)->toBe('Banco Ganadero S.A.');

    $statusResponse = $this->actingAs($superAdmin)->post(route('bancos.estado', $banco), [
        'estado' => 'inactivo',
    ]);

    $statusResponse->assertRedirect();
    expect($banco->fresh()->estado)->toBe('inactivo');
});

test('SUPERADMIN: valida código único y formato de color hexadecimal', function () {
    $superAdmin = User::factory()->create([
        'rol' => 'administrador',
        'banco_id' => null,
        'estado' => 'activo',
    ]);

    Banco::create([
        'nombre' => 'Banco Unión',
        'codigo' => 'BUN',
        'color_primario' => '#047857',
        'estado' => 'activo',
    ]);

    $response = $this->actingAs($superAdmin)->post(route('bancos.store'), [
        'nombre' => 'Banco Unión Duplicado',
        'codigo' => 'BUN',
        'color_primario' => 'no-es-color',
        'estado' => 'activo',
        'crear_admin' => false,
    ]);

    $response->assertSessionHasErrors(['codigo', 'color_primario']);
});

test('SEGURIDAD: un administrador de un banco específico no puede gestionar instituciones bancarias', function () {
    $banco = Banco::create([
        'nombre' => 'Banco Unión',
        'codigo' => 'BUN',
        'color_primario' => '#047857',
        'estado' => 'activo',
    ]);

    $tenantAdmin = User::factory()->create([
        'rol' => 'administrador',
        'banco_id' => $banco->id,
        'estado' => 'activo',
    ]);

    $this->actingAs($tenantAdmin)
        ->get(route('bancos.index'))
        ->assertForbidden();

    $this->actingAs($tenantAdmin)
        ->post(route('bancos.store'), [
            'nombre' => 'Banco No Autorizado',
            'codigo' => 'BNA',
            'color_primario' => '#1E40AF',
            'estado' => 'activo',
        ])
        ->assertForbidden();
});

test('SEGURIDAD: un cajero no puede acceder a la gestión de bancos', function () {
    $cajero = User::factory()->create([
        'rol' => 'cajero',
        'banco_id' => null,
        'estado' => 'activo',
    ]);

    $this->actingAs($cajero)
        ->get(route('bancos.index'))
        ->assertForbidden();
});

test('SECRETO BANCARIO: el Super Administrador no puede acceder a clientes, cuentas ni operaciones privadas', function () {
    $superAdmin = User::factory()->create([
        'rol' => 'administrador',
        'banco_id' => null,
        'estado' => 'activo',
    ]);

    // Sí puede acceder a su panel global, bancos y usuarios
    $this->actingAs($superAdmin)->get(route('dashboard'))->assertOk();
    $this->actingAs($superAdmin)->get(route('bancos.index'))->assertOk();
    $this->actingAs($superAdmin)->get(route('usuarios.index'))->assertOk();

    // Bloqueado por Secreto Bancario en módulos privados de los bancos
    $this->actingAs($superAdmin)->get(route('clientes.index'))->assertForbidden();
    $this->actingAs($superAdmin)->get(route('cuentas.index'))->assertForbidden();
    $this->actingAs($superAdmin)->get(route('depositos.index'))->assertForbidden();
    $this->actingAs($superAdmin)->get(route('retiros.index'))->assertForbidden();
    $this->actingAs($superAdmin)->get(route('transferencias.index'))->assertForbidden();
    $this->actingAs($superAdmin)->get(route('prestamos.index'))->assertForbidden();
    $this->actingAs($superAdmin)->get(route('reportes.index'))->assertForbidden();
});

test('SECRETO BANCARIO: un administrador de banco sí puede acceder a los clientes y cuentas de su banco', function () {
    $banco = Banco::create([
        'nombre' => 'Banco Mercantil Santa Cruz',
        'codigo' => 'BMSC',
        'color_primario' => '#1E3A8A',
        'estado' => 'activo',
    ]);

    $tenantAdmin = User::factory()->create([
        'rol' => 'administrador',
        'banco_id' => $banco->id,
        'estado' => 'activo',
    ]);

    $this->actingAs($tenantAdmin)->get(route('clientes.index'))->assertOk();
    $this->actingAs($tenantAdmin)->get(route('cuentas.index'))->assertOk();
});
