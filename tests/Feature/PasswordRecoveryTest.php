<?php

use App\Models\User;
use Illuminate\Support\Facades\Hash;

test('HU-RECUPERACION: la pantalla de recuperacion de contrasena se renderiza correctamente', function () {
    $response = $this->get(route('password.request'));

    $response->assertStatus(200);
});

test('HU-RECUPERACION: se valida el formato del correo electronico al solicitar restablecimiento', function () {
    $response = $this->post(route('password.email'), [
        'email' => 'correo-invalido',
    ]);

    $response->assertSessionHasErrors(['email']);
});

test('HU-RECUPERACION: genera una contrasena temporal activa que permite iniciar sesion de inmediato', function () {
    $user = User::factory()->create([
        'email' => 'operador@bancario.com.bo',
        'password' => Hash::make('ClaveAntigua123!'),
        'rol' => 'cajero',
        'estado' => 'activo',
    ]);

    $response = $this->post(route('password.email'), [
        'email' => $user->email,
    ]);

    $response->assertSessionHas('codigo_temporal');
    $response->assertSessionHas('status');

    $codigoTemporal = session('codigo_temporal');
    expect($codigoTemporal)->not->toBeEmpty();

    // Comprobar que el usuario ahora tiene el código temporal como clave activa en base de datos
    $user->refresh();
    expect(Hash::check($codigoTemporal, $user->password))->toBeTrue();

    // Iniciar sesión con el correo y el código temporal generado
    $loginResponse = $this->post(route('login'), [
        'email' => $user->email,
        'password' => $codigoTemporal,
    ]);

    $loginResponse->assertRedirect(route('dashboard', absolute: false));
    $this->assertAuthenticatedAs($user);
});
