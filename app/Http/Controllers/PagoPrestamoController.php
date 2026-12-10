<?php

namespace App\Http\Controllers;

use App\Models\Bitacora;
use App\Models\Cuenta;
use App\Models\CuotaAmortizacion;
use App\Models\Movimiento;
use App\Models\PagoPrestamo;
use App\Models\Prestamo;
use Illuminate\Http\RedirectResponse;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;
use Illuminate\Validation\ValidationException;
use Inertia\Inertia;
use Inertia\Response;

class PagoPrestamoController extends Controller
{
    /**
     * Muestra la pantalla para procesar el pago de cuotas de préstamos (RF-025).
     */
    public function create(Request $request): Response
    {
        $codigoPrestamo = trim((string) $request->input('codigo', ''));
        $prestamo = null;

        if ($codigoPrestamo !== '') {
            $prestamo = Prestamo::with([
                'cliente.cuentas' => fn ($q) => $q->where('estado', 'activa')->orderBy('id'),
                'cuentaDesembolso',
                'cuotas' => fn ($q) => $q->orderBy('numero_cuota'),
            ])
                ->where('codigo', $codigoPrestamo)
                ->first();
        }

        return Inertia::render('pagos-prestamo/Create', [
            'prestamoSeleccionado' => $prestamo,
        ]);
    }

    /**
     * Procesa el cobro de una cuota mensual o pago extraordinario (RF-025),
     * debitando la cuenta bancaria del cliente cuando se paga con débito en cuenta
     * y registrando el asiento en la tabla movimientos.
     */
    public function store(Request $request): RedirectResponse
    {
        $validated = $request->validate([
            'prestamo_id' => ['required', 'exists:prestamos,id'],
            'tipo' => ['required', 'in:cuota_mensual,anticipado,cancelacion_total'],
            'monto' => ['required', 'numeric', 'min:1'],
            'cuota_id' => ['nullable', 'exists:cuota_amortizacions,id'],
            'metodo_pago' => ['nullable', 'in:debito_cuenta,efectivo'],
            'cuenta_id' => ['nullable', 'exists:cuentas,id'],
        ]);

        $monto = round((float) $validated['monto'], 2);

        $pago = DB::transaction(function () use ($validated, $monto, $request): PagoPrestamo {
            /** @var Prestamo $prestamo */
            $prestamo = Prestamo::where('id', $validated['prestamo_id'])->lockForUpdate()->firstOrFail();

            if (! in_array($prestamo->estado, ['al_dia', 'moroso', 'desembolsado'], true)) {
                throw ValidationException::withMessages([
                    'prestamo_id' => "El préstamo no está activo para recibir pagos (Estado: {$prestamo->estado}).",
                ]);
            }

            $metodoPago = $validated['metodo_pago'] ?? ($prestamo->cuenta_desembolso_id ? 'debito_cuenta' : 'efectivo');
            $cuentaDebito = null;
            $saldoCuentaPrevio = null;

            if ($metodoPago === 'debito_cuenta') {
                $cuentaId = $validated['cuenta_id'] ?? $prestamo->cuenta_desembolso_id;
                if (! $cuentaId) {
                    throw ValidationException::withMessages([
                        'cuenta_id' => 'Debe seleccionar una cuenta bancaria del cliente para procesar el débito.',
                    ]);
                }

                /** @var Cuenta $cuentaDebito */
                $cuentaDebito = Cuenta::where('id', $cuentaId)
                    ->where('cliente_id', $prestamo->cliente_id)
                    ->lockForUpdate()
                    ->first();

                if (! $cuentaDebito) {
                    throw ValidationException::withMessages([
                        'cuenta_id' => 'La cuenta seleccionada no pertenece al titular del préstamo.',
                    ]);
                }

                if ($cuentaDebito->estado !== 'activa') {
                    throw ValidationException::withMessages([
                        'cuenta_id' => "La cuenta {$cuentaDebito->numero_cuenta} está {$cuentaDebito->estado} y no permite débitos.",
                    ]);
                }

                if ((float) $cuentaDebito->saldo < $monto) {
                    throw ValidationException::withMessages([
                        'cuenta_id' => 'Saldo insuficiente en la cuenta '.
                            "{$cuentaDebito->numero_cuenta} (Disponible: Bs. ".
                            number_format((float) $cuentaDebito->saldo, 2).').',
                    ]);
                }

                $saldoCuentaPrevio = (float) $cuentaDebito->saldo;
                $cuentaDebito->saldo = round((float) $cuentaDebito->saldo - $monto, 2);
                $cuentaDebito->saldo_contable = round((float) $cuentaDebito->saldo_contable - $monto, 2);
                $cuentaDebito->save();
            }

            $saldoPrevio = (float) $prestamo->saldo_pendiente;
            $capitalAbonado = 0.00;
            $interesAbonado = 0.00;
            $cuotaId = $validated['cuota_id'] ?? null;

            if ($validated['tipo'] === 'cuota_mensual') {
                /** @var CuotaAmortizacion|null $cuota */
                $cuota = null;
                if ($cuotaId) {
                    $cuota = CuotaAmortizacion::where('id', $cuotaId)
                        ->where('prestamo_id', $prestamo->id)
                        ->lockForUpdate()
                        ->first();
                } else {
                    $cuota = CuotaAmortizacion::where('prestamo_id', $prestamo->id)
                        ->whereIn('estado', ['pendiente', 'vencida', 'pagada_parcial'])
                        ->orderBy('numero_cuota')
                        ->lockForUpdate()
                        ->first();
                }

                if ($cuota) {
                    $cuotaId = $cuota->id;
                    $pagadoPrevio = (float) $cuota->monto_pagado;
                    $nuevoPagado = round($pagadoPrevio + $monto, 2);
                    $cuotaTotal = round((float) $cuota->cuota_total, 2);

                    $capitalPendienteCuota = max(0.0, round((float) $cuota->capital - $pagadoPrevio, 2));
                    $capitalAbonado = min($monto, $capitalPendienteCuota > 0 ? $capitalPendienteCuota : (float) $cuota->capital);
                    $interesAbonado = round(max(0.0, $monto - $capitalAbonado), 2);

                    $cuota->monto_pagado = $nuevoPagado;
                    $cuota->fecha_pago = now()->toDateString();
                    $cuota->estado = $nuevoPagado >= $cuotaTotal ? 'pagada' : 'pagada_parcial';
                    $cuota->save();
                } else {
                    $capitalAbonado = $monto;
                }
            } else {
                // Pago anticipado o cancelación total va directo al capital
                $capitalAbonado = min($monto, $saldoPrevio);
                $interesAbonado = round(max(0.0, $monto - $capitalAbonado), 2);
            }

            $saldoPosterior = round(max(0.0, $saldoPrevio - $capitalAbonado), 2);
            $prestamo->saldo_pendiente = $saldoPosterior;

            // Si ya no queda saldo pendiente, el préstamo queda cancelado en su totalidad
            if ($saldoPosterior <= 0) {
                $prestamo->estado = 'cancelado';
                CuotaAmortizacion::where('prestamo_id', $prestamo->id)
                    ->where('estado', '!=', 'pagada')
                    ->update(['estado' => 'pagada', 'fecha_pago' => now()->toDateString()]);
            }

            $prestamo->save();

            $referencia = 'PAG-'.strtoupper(Str::random(10));

            $pago = PagoPrestamo::create([
                'referencia' => $referencia,
                'monto' => $monto,
                'tipo' => $validated['tipo'],
                'capital_abonado' => $capitalAbonado,
                'interes_abonado' => $interesAbonado,
                'saldo_pendiente_previo' => $saldoPrevio,
                'saldo_pendiente_posterior' => $saldoPosterior,
                'prestamo_id' => $prestamo->id,
                'cuota_id' => $cuotaId,
                'cajero_id' => $request->user()?->id,
            ]);

            if ($cuentaDebito !== null) {
                Movimiento::create([
                    'referencia' => 'MOV-'.strtoupper(Str::random(10)),
                    'tipo' => 'pago_prestamo',
                    'naturaleza' => 'debito',
                    'monto' => $monto,
                    'saldo_previo' => $saldoCuentaPrevio,
                    'saldo_posterior' => $cuentaDebito->saldo,
                    'canal' => 'ventanilla',
                    'descripcion' => "Pago de préstamo {$prestamo->codigo} (Ref: {$referencia})",
                    'cuenta_id' => $cuentaDebito->id,
                    'usuario_id' => $request->user()?->id,
                    'transaccion_type' => PagoPrestamo::class,
                    'transaccion_id' => $pago->id,
                ]);
            }

            $detalleCuenta = $cuentaDebito
                ? " desde cuenta {$cuentaDebito->numero_cuenta}"
                : ' en efectivo en ventanilla';

            Bitacora::registrar(
                accion: 'Cobro de Cuota de Préstamo',
                detalles: "Pago de Bs. {$monto} para el préstamo {$prestamo->codigo}{$detalleCuenta}. Ref: {$referencia}",
                tablaAfectada: 'pago_prestamos',
                registroId: $pago->id
            );

            return $pago;
        });

        return redirect()->route('pagos-prestamo.show', $pago->id)
            ->with('success', 'Pago de cuota procesado exitosamente.');
    }

    /**
     * Muestra el comprobante del pago de préstamo.
     */
    public function show(PagoPrestamo $pagoPrestamo): Response
    {
        $pagoPrestamo->load(['prestamo.cliente', 'prestamo.cuentaDesembolso', 'cuota', 'cajero', 'movimientos.cuenta']);

        return Inertia::render('pagos-prestamo/Show', [
            'pago' => $pagoPrestamo,
        ]);
    }
}
