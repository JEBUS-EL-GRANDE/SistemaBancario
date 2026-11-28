<?php

namespace App\Http\Controllers\Auth;

use App\Http\Controllers\Controller;
use App\Models\Bitacora;
use App\Models\User;
use Illuminate\Http\RedirectResponse;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Hash;
use Illuminate\Support\Facades\Mail;
use Illuminate\Support\Str;
use Inertia\Inertia;
use Inertia\Response;

class PasswordResetLinkController extends Controller
{
    /**
     * Muestra la pantalla de recuperación de contraseña con código temporal.
     */
    public function create(Request $request): Response
    {
        return Inertia::render('auth/ForgotPassword', [
            'status' => $request->session()->get('status'),
            'codigoTemporal' => $request->session()->get('codigo_temporal'),
            'emailRecuperado' => $request->session()->get('email_recuperado'),
        ]);
    }

    /**
     * Valida el correo y genera un código que se convierte de inmediato en la nueva contraseña temporal.
     */
    public function store(Request $request): RedirectResponse
    {
        $request->validate([
            'email' => 'required|email',
        ], [
            'email.required' => 'El correo electrónico es obligatorio.',
            'email.email' => 'Debes ingresar un formato de correo electrónico válido.',
        ]);

        $user = User::withoutGlobalScopes()->where('email', $request->email)->first();

        if (! $user) {
            return back()->withErrors([
                'email' => 'No se encontró ningún usuario bancario registrado con ese correo electrónico.',
            ]);
        }

        // Generar código bancario de acceso temporal (ej: BUN-584920)
        $prefijo = $user->banco ? $user->banco->codigo : 'BUN';
        $codigoNumerico = str_pad((string) random_int(100000, 999999), 6, '0', STR_PAD_LEFT);
        $claveTemporal = "{$prefijo}-{$codigoNumerico}";

        // Asignar el código directamente como su nueva contraseña válida en base de datos
        $user->forceFill([
            'password' => Hash::make($claveTemporal),
            'remember_token' => Str::random(60),
        ])->save();

        // Registro obligatorio de auditoría bancaria
        Bitacora::registrar(
            accion: 'Clave Temporal Generada',
            detalles: "Se generó una contraseña temporal para el usuario {$user->email}",
            tablaAfectada: 'users',
            registroId: $user->id
        );

        // Envío del correo al email registrado (Google Gmail o registro en logs)
        try {
            Mail::raw(
                "Estimado(a) {$user->name}:\n\n".
                "Has solicitado restablecer tu acceso al Sistema Bancario Modular.\n\n".
                "Tu CÓDIGO / CONTRASEÑA TEMPORAL DE ACCESO es:\n".
                "=========================================\n".
                "      {$claveTemporal}\n".
                "=========================================\n\n".
                "Instrucciones de ingreso:\n".
                "1. Ve a la pantalla de inicio de sesión.\n".
                "2. Ingresa tu correo: {$user->email}\n".
                "3. Ingresa tu código como contraseña: {$claveTemporal}\n\n".
                "Por tu seguridad, una vez dentro del sistema puedes cambiar esta clave en tu perfil.\n\n".
                "Atentamente,\n".
                'Seguridad y Operaciones Bancarias',
                function ($message) use ($user) {
                    $message->to($user->email)
                        ->subject('Clave Temporal de Acceso - Sistema Bancario');
                }
            );
        } catch (\Throwable $e) {
            // Continuar incluso si el servidor local no tiene salida SMTP externa
        }

        return back()
            ->with('status', '¡Código generado exitosamente! Se ha enviado a tu correo y ahora es tu contraseña temporal de acceso.')
            ->with('codigo_temporal', $claveTemporal)
            ->with('email_recuperado', $user->email);
    }
}
