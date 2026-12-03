<?php

namespace App\Http\Controllers;

use App\Models\Banco;
use App\Models\Bitacora;
use App\Models\User;
use Illuminate\Http\RedirectResponse;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Hash;
use Illuminate\Validation\Rule;
use Illuminate\Validation\Rules\Password;
use Inertia\Inertia;
use Inertia\Response;

class BancoController extends Controller
{
    /**
     * Muestra el listado de instituciones bancarias (inquilinos / tenants) de la plataforma.
     */
    public function index(Request $request): Response
    {
        $search = $request->input('search');
        $estado = $request->input('estado');

        $bancos = Banco::query()
            ->withCount(['usuarios', 'clientes', 'cuentas'])
            ->when($search, function ($query, $search) {
                $query->where(function ($subQuery) use ($search) {
                    $subQuery->where('nombre', 'like', "%{$search}%")
                        ->orWhere('codigo', 'like', "%{$search}%")
                        ->orWhere('sigla', 'like', "%{$search}%")
                        ->orWhere('nit', 'like', "%{$search}%");
                });
            })
            ->when($estado, fn ($query, $estado) => $query->where('estado', $estado))
            ->orderBy('id', 'asc')
            ->paginate(10)
            ->withQueryString();

        return Inertia::render('bancos/Index', [
            'bancos' => $bancos,
            'filters' => [
                'search' => $search,
                'estado' => $estado,
            ],
            'resumen' => [
                'total_bancos' => Banco::count(),
                'bancos_activos' => Banco::where('estado', 'activo')->count(),
                'bancos_inactivos' => Banco::where('estado', 'inactivo')->count(),
            ],
        ]);
    }

    /**
     * Muestra el formulario para registrar una nueva institución bancaria.
     */
    public function create(): Response
    {
        return Inertia::render('bancos/Create');
    }

    /**
     * Almacena una nueva institución bancaria y opcionalmente su administrador inicial.
     */
    public function store(Request $request): RedirectResponse
    {
        $request->merge([
            'codigo' => strtoupper(trim((string) $request->input('codigo', ''))),
        ]);

        $rules = [
            'nombre' => ['required', 'string', 'max:100'],
            'codigo' => ['required', 'string', 'max:10', 'regex:/^[A-Z0-9_-]+$/', 'unique:bancos,codigo'],
            'sigla' => ['nullable', 'string', 'max:20'],
            'color_primario' => ['required', 'string', 'regex:/^#[0-9A-Fa-f]{6}$/'],
            'nit' => ['nullable', 'string', 'max:30'],
            'direccion' => ['nullable', 'string', 'max:255'],
            'telefono' => ['nullable', 'string', 'max:30'],
            'estado' => ['required', 'in:activo,inactivo'],
            'crear_admin' => ['boolean'],
        ];

        if ($request->boolean('crear_admin')) {
            $rules['admin_name'] = ['required', 'string', 'max:100'];
            $rules['admin_apellidos'] = ['nullable', 'string', 'max:100'];
            $rules['admin_username'] = ['required', 'string', 'max:50', 'unique:users,username', 'regex:/^[a-zA-Z0-9_.-]+$/'];
            $rules['admin_email'] = ['required', 'string', 'email', 'max:150', 'unique:users,email'];
            $rules['admin_password'] = ['required', Password::defaults()];
        }

        $validated = $request->validate($rules, [
            'codigo.unique' => 'Ya existe una institución bancaria con ese código.',
            'codigo.regex' => 'El código solo puede contener letras mayúsculas, números, guiones o guion bajo.',
            'color_primario.regex' => 'El color primario debe tener un formato hexadecimal válido (ej. #1E40AF).',
            'admin_username.unique' => 'Ese nombre de usuario para el administrador ya está en uso.',
            'admin_email.unique' => 'Ese correo electrónico para el administrador ya está registrado.',
        ]);

        $banco = DB::transaction(function () use ($validated, $request): Banco {
            $banco = Banco::create([
                'nombre' => $validated['nombre'],
                'codigo' => $validated['codigo'],
                'sigla' => $validated['sigla'] ?: $validated['codigo'],
                'color_primario' => $validated['color_primario'],
                'nit' => $validated['nit'] ?? null,
                'direccion' => $validated['direccion'] ?? null,
                'telefono' => $validated['telefono'] ?? null,
                'estado' => $validated['estado'],
            ]);

            if ($request->boolean('crear_admin')) {
                User::create([
                    'banco_id' => $banco->id,
                    'name' => $validated['admin_name'],
                    'apellidos' => $validated['admin_apellidos'] ?? null,
                    'username' => $validated['admin_username'],
                    'email' => $validated['admin_email'],
                    'password' => Hash::make($validated['admin_password']),
                    'rol' => 'administrador',
                    'estado' => 'activo',
                ]);
            }

            Bitacora::registrar(
                accion: 'Creación de Banco',
                detalles: "Institución bancaria '{$banco->nombre}' ({$banco->codigo}) registrada en la plataforma",
                tablaAfectada: 'bancos',
                registroId: $banco->id
            );

            return $banco;
        });

        $mensaje = $request->boolean('crear_admin')
            ? "Institución bancaria '{$banco->nombre}' ({$banco->codigo}) y su administrador inicial creados exitosamente."
            : "Institución bancaria '{$banco->nombre}' ({$banco->codigo}) registrada exitosamente.";

        return redirect()->route('bancos.index')->with('success', $mensaje);
    }

    /**
     * Muestra el formulario para editar una institución bancaria existente.
     */
    public function edit(Banco $banco): Response
    {
        $banco->loadCount(['usuarios', 'clientes', 'cuentas']);

        return Inertia::render('bancos/Edit', [
            'banco' => $banco,
        ]);
    }

    /**
     * Actualiza la configuración de una institución bancaria.
     */
    public function update(Request $request, Banco $banco): RedirectResponse
    {
        $request->merge([
            'codigo' => strtoupper(trim((string) $request->input('codigo', ''))),
        ]);

        $validated = $request->validate([
            'nombre' => ['required', 'string', 'max:100'],
            'codigo' => [
                'required',
                'string',
                'max:10',
                'regex:/^[A-Z0-9_-]+$/',
                Rule::unique('bancos', 'codigo')->ignore($banco->id),
            ],
            'sigla' => ['nullable', 'string', 'max:20'],
            'color_primario' => ['required', 'string', 'regex:/^#[0-9A-Fa-f]{6}$/'],
            'nit' => ['nullable', 'string', 'max:30'],
            'direccion' => ['nullable', 'string', 'max:255'],
            'telefono' => ['nullable', 'string', 'max:30'],
            'estado' => ['required', 'in:activo,inactivo'],
        ], [
            'codigo.unique' => 'Ya existe otra institución bancaria con ese código.',
            'codigo.regex' => 'El código solo puede contener letras mayúsculas, números, guiones o guion bajo.',
            'color_primario.regex' => 'El color primario debe tener un formato hexadecimal válido (ej. #1E40AF).',
        ]);

        $banco->update([
            'nombre' => $validated['nombre'],
            'codigo' => $validated['codigo'],
            'sigla' => $validated['sigla'] ?: $validated['codigo'],
            'color_primario' => $validated['color_primario'],
            'nit' => $validated['nit'] ?? null,
            'direccion' => $validated['direccion'] ?? null,
            'telefono' => $validated['telefono'] ?? null,
            'estado' => $validated['estado'],
        ]);

        Bitacora::registrar(
            accion: 'Actualización de Banco',
            detalles: "Institución bancaria '{$banco->nombre}' ({$banco->codigo}) actualizada (Estado: {$banco->estado})",
            tablaAfectada: 'bancos',
            registroId: $banco->id
        );

        return redirect()->route('bancos.index')
            ->with('success', "Institución bancaria '{$banco->nombre}' actualizada correctamente.");
    }

    /**
     * Activa o desactiva una institución bancaria de la plataforma.
     */
    public function cambiarEstado(Request $request, Banco $banco): RedirectResponse
    {
        $validated = $request->validate([
            'estado' => ['required', 'in:activo,inactivo'],
        ]);

        $estadoAnterior = $banco->estado;
        $banco->estado = $validated['estado'];
        $banco->save();

        Bitacora::registrar(
            accion: 'Cambio de Estado de Banco',
            detalles: "Banco '{$banco->nombre}' ({$banco->codigo}) cambió de {$estadoAnterior} a {$banco->estado}",
            tablaAfectada: 'bancos',
            registroId: $banco->id
        );

        return back()->with('success', "Estado del banco '{$banco->nombre}' cambiado a '{$banco->estado}'.");
    }
}
