<?php

use App\Models\User;
use Illuminate\Support\Facades\Hash;
use Illuminate\Support\Facades\Password;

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

test('HU-RECUPERACION: un usuario registrado puede solicitar enlace de recuperacion de contrasena', function () {
    $user = User::factory()->create([
        'email' => 'funcionario@bancounion.com.bo',
        'rol' => 'cajero',
    ]);

    $response = $this->post(route('password.email'), [
        'email' => $user->email,
    ]);

    $response->assertSessionHas('status');
    $response->assertSessionHas('demo_reset_url');
});

test('HU-RECUPERACION: la pantalla de restablecimiento carga con token valido', function () {
    $user = User::factory()->create([
        'email' => 'analista@bmsc.com.bo',
        'rol' => 'ejecutivo_credito',
    ]);

    $token = Password::broker()->createToken($user);

    $response = $this->get(route('password.reset', [
        'token' => $token,
        'email' => $user->email,
    ]));

    $response->assertStatus(200);
});

test('HU-RECUPERACION: un usuario puede actualizar su contrasena y volver a iniciar sesion exitosamente', function () {
    $user = User::factory()->create([
        'email' => 'operador@bancario.com.bo',
        'password' => Hash::make('ClaveAntigua123!'),
        'rol' => 'cajero',
        'estado' => 'activo',
    ]);

    $token = Password::broker()->createToken($user);

    $response = $this->post(route('password.store'), [
        'token' => $token,
        'email' => $user->email,
        'password' => 'NuevaClaveSegura2026!',
        'password_confirmation' => 'NuevaClaveSegura2026!',
    ]);

    $response->assertRedirect(route('login'));
    $response->assertSessionHas('status');

    // Verificar que la nueva clave quedó persistida en la base de datos
    $user->refresh();
    expect(Hash::check('NuevaClaveSegura2026!', $user->password))->toBeTrue();

    // Comprobar inicio de sesión con la nueva contraseña
    $loginResponse = $this->post(route('login'), [
        'email' => $user->email,
        'password' => 'NuevaClaveSegura2026!',
    ]);

    $loginResponse->assertRedirect(route('dashboard', absolute: false));
    $this->assertAuthenticatedAs($user);
});
