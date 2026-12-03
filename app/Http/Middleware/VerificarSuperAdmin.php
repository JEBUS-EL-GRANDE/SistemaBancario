<?php

namespace App\Http\Middleware;

use App\Models\Bitacora;
use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

class VerificarSuperAdmin
{
    /**
     * Middleware Multi-Tenant: permite el acceso únicamente al Super Administrador
     * de la plataforma (rol administrador sin banco_id asignado).
     *
     * @param  Closure(Request): (Response)  $next
     */
    public function handle(Request $request, Closure $next): Response
    {
        $user = $request->user();

        if (! $user || ! $user->isSuperAdministrador()) {
            Bitacora::registrar(
                'autenticacion',
                "Acceso denegado a gestión multi-banco [{$request->path()}] para usuario [{$user?->username}]",
                $user?->id,
            );

            abort(403, 'Solo el Super Administrador de la plataforma puede gestionar instituciones bancarias.');
        }

        return $next($request);
    }
}
