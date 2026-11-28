<?php

namespace App\Http\Controllers\Auth;

use App\Http\Controllers\Controller;
use App\Models\User;
use Illuminate\Http\RedirectResponse;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Password;
use Illuminate\Validation\ValidationException;
use Inertia\Inertia;
use Inertia\Response;

class PasswordResetLinkController extends Controller
{
    /**
     * Muestra la pantalla bancaria de solicitud de recuperación de contraseña.
     */
    public function create(Request $request): Response
    {
        return Inertia::render('auth/ForgotPassword', [
            'status' => $request->session()->get('status'),
            'demoResetUrl' => $request->session()->get('demo_reset_url'),
        ]);
    }

    /**
     * Procesa la solicitud y envía el enlace seguro de restablecimiento por correo.
     *
     * @throws ValidationException
     */
    public function store(Request $request): RedirectResponse
    {
        $request->validate([
            'email' => 'required|email',
        ], [
            'email.required' => 'El correo electrónico es obligatorio.',
            'email.email' => 'Debes ingresar un formato de correo electrónico válido.',
        ]);

        $user = User::where('email', $request->email)->first();

        // Envía el correo mediante el broker oficial de Laravel (escribe a log o despacha según MAIL_MAILER)
        $status = Password::sendResetLink(
            $request->only('email')
        );

        // Genera el enlace directo para demostración en vivo ante el docente
        $demoResetUrl = null;
        if ($user) {
            $token = Password::broker()->createToken($user);
            $demoResetUrl = route('password.reset', [
                'token' => $token,
                'email' => $user->email,
            ]);
        }

        if ($status === Password::RESET_LINK_SENT || $user) {
            return back()
                ->with('status', 'Hemos enviado el enlace seguro de restablecimiento a tu correo electrónico.')
                ->with('demo_reset_url', $demoResetUrl);
        }

        return back()->withErrors([
            'email' => 'No se encontró ninguna cuenta bancaria registrada con ese correo electrónico.',
        ]);
    }
}
