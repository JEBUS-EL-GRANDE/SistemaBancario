<?php

use App\Http\Middleware\HandleInertiaRequests;
use App\Http\Middleware\RegistrarAcceso;
use App\Http\Middleware\VerificarInquilino;
use App\Http\Middleware\VerificarRol;
use App\Http\Middleware\VerificarSuperAdmin;
use Illuminate\Foundation\Application;
use Illuminate\Foundation\Configuration\Exceptions;
use Illuminate\Foundation\Configuration\Middleware;
use Illuminate\Http\Middleware\AddLinkHeadersForPreloadedAssets;

return Application::configure(basePath: dirname(__DIR__))
    ->withRouting(
        web: __DIR__.'/../routes/web.php',
        commands: __DIR__.'/../routes/console.php',
        health: '/up',
    )
    ->withMiddleware(function (Middleware $middleware) {
        $middleware->web(append: [
            HandleInertiaRequests::class,
            AddLinkHeadersForPreloadedAssets::class,
            RegistrarAcceso::class,
        ]);

        // Alias para RBAC: ->middleware('rol:administrador,cajero') y aislamiento multi-banco
        $middleware->alias([
            'rol' => VerificarRol::class,
            'superadmin' => VerificarSuperAdmin::class,
            'inquilino' => VerificarInquilino::class,
        ]);
    })
    ->withExceptions(function (Exceptions $exceptions) {
        //
    })->create();
