<?php

namespace App\Http\Middleware;

use App\Models\Bitacora;
use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

class VerificarInquilino
{
    /**
     * Middleware de Secreto Bancario / Aislamiento Multi-Tenant:
     * Impide que el Super Administrador global (banco_id = null) acceda a
     * expedientes de clientes, cuentas u operaciones financieras privadas de los bancos.
     *
     * @param  Closure(Request): (Response)  $next
     */
    public function handle(Request $request, Closure $next): Response
    {
        $user = $request->user();

        if ($user && $user->isSuperAdministrador()) {
            Bitacora::registrar(
                'autenticacion',
                "Bloqueo por Secreto Bancario: Super Admin [{$user->username}] intentó acceder a [{$request->path()}]",
                $user->id,
            );

            abort(403, 'Por política de Secreto Bancario, el Super Administrador solo gestiona instituciones bancarias y usuarios.');
        }

        return $next($request);
    }
}
