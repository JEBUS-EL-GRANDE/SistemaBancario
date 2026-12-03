<?php

namespace Database\Seeders;

use App\Models\Banco;
use App\Models\User;
use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;

class CargaMasivaClientesSeeder extends Seeder
{
    /**
     * Inserta 1,200 clientes y 1,200 cuentas bancarias para pruebas de volumen y rendimiento (> 1,000 registros).
     */
    public function run(): void
    {
        $bancos = Banco::where('estado', 'activo')->orderBy('id')->get();

        if ($bancos->isEmpty()) {
            $this->command?->warn('No existen bancos activos. Ejecuta BancoSeeder primero.');

            return;
        }

        // Evitar duplicados si el seeder ya fue ejecutado
        $yaExisten = DB::table('clientes')
            ->where('numero_documento', 'like', 'MASIVO-%')
            ->count();

        if ($yaExisten >= 1200) {
            $this->command?->info("Ya existen {$yaExisten} clientes de carga masiva en la base de datos.");

            return;
        }

        $nombres = [
            'Alejandro', 'Valeria', 'Sebastián', 'Camila', 'Mateo', 'Sofía',
            'Diego', 'Lucía', 'Gabriel', 'Mariana', 'Nicolás', 'Daniela',
            'Carlos', 'Andrea', 'Fernando', 'Paula', 'Rodrigo', 'Natalia',
            'Mauricio', 'Fernanda', 'Jorge', 'Adriana', 'Luis', 'Carolina',
        ];

        $apellidos = [
            'Quispe Mamani', 'Vargas Paredes', 'Rojas Justiniano', 'Mendoza Cuéllar',
            'Flores Morales', 'Gutiérrez Mercado', 'Suárez Montero', 'Torrico Saucedo',
            'Paz Antelo', 'Camacho Vaca', 'Salazar Roca', 'Chávez Cabrera',
            'Ortiz Méndez', 'Peña Zambrana', 'Ríos Sandoval', 'Castillo Hurtado',
            'Velasco Añez', 'Guzmán López', 'Herrera Dorado', 'Pinto Arce',
        ];

        $ciudades = [
            'Santa Cruz de la Sierra', 'La Paz', 'Cochabamba', 'Sucre', 'Tarija', 'Oruro',
        ];

        // Mapear un usuario registrador por banco (o el primero disponible)
        $registradorPorBanco = [];
        foreach ($bancos as $banco) {
            $registradorPorBanco[$banco->id] = User::where('banco_id', $banco->id)->value('id')
                ?? User::value('id');
        }

        // Distribuir 1,200 clientes entre los 2 bancos principales (600 BUN, 600 BMSC) o entre todos si hay otros
        $bancosObjetivo = $bancos->take(2)->values();
        $totalObjetivos = $bancosObjetivo->count();
        $totalInsertar = 1200;
        $ahora = now();

        $inicio = microtime(true);

        $loteClientes = [];
        $codigosGenerados = [];

        for ($i = $yaExisten + 1; $i <= $totalInsertar; $i++) {
            $banco = $bancosObjetivo[($i - 1) % $totalObjetivos];
            $nombre = $nombres[($i * 7) % count($nombres)];
            $apellido = $apellidos[($i * 11) % count($apellidos)];
            $ciudad = $ciudades[$i % count($ciudades)];
            $numPad = str_pad((string) $i, 4, '0', STR_PAD_LEFT);
            $documento = "MASIVO-{$banco->codigo}-{$numPad}";
            $email = strtolower("cliente.{$banco->codigo}.{$numPad}@bancosistema.bo");

            $loteClientes[] = [
                'banco_id' => $banco->id,
                'nombres' => $nombre,
                'apellidos' => $apellido,
                'tipo_documento' => 'ci',
                'numero_documento' => $documento,
                'email' => $email,
                'telefono' => '7'.str_pad((string) (1000000 + $i * 37), 7, '0', STR_PAD_LEFT),
                'direccion' => "Av. Principal #{$i}, {$ciudad} - Bolivia",
                'fecha_nacimiento' => sprintf('%04d-%02d-%02d', 1970 + ($i % 35), 1 + ($i % 12), 1 + ($i % 28)),
                'estado' => 'activo',
                'user_id' => null,
                'registrado_por' => $registradorPorBanco[$banco->id],
                'created_at' => $ahora,
                'updated_at' => $ahora,
            ];
            $codigosGenerados[] = $documento;

            if (count($loteClientes) === 200) {
                DB::table('clientes')->insert($loteClientes);
                $loteClientes = [];
            }
        }

        if (! empty($loteClientes)) {
            DB::table('clientes')->insert($loteClientes);
        }

        // Crear una cuenta bancaria activa para cada cliente masivo insertado
        $clientesMasivos = DB::table('clientes')
            ->whereIn('numero_documento', $codigosGenerados)
            ->get(['id', 'banco_id', 'numero_documento']);

        $loteCuentas = [];
        foreach ($clientesMasivos as $idx => $cli) {
            $seq = str_pad((string) ($idx + 1), 6, '0', STR_PAD_LEFT);
            $saldo = round(500 + (($idx * 137) % 45000) + (($idx % 99) / 100), 2);
            $loteCuentas[] = [
                'banco_id' => $cli->banco_id,
                'numero_cuenta' => sprintf('%d900-%s-%04d', $cli->banco_id, $seq, $cli->id % 10000),
                'tipo' => $idx % 3 === 0 ? 'corriente' : 'ahorro',
                'moneda' => $idx % 5 === 0 ? 'USD' : 'BOB',
                'saldo' => $saldo,
                'saldo_contable' => $saldo,
                'limite_retiro_diario' => 10000.00,
                'retiro_acumulado_hoy' => 0.00,
                'fecha_reset_retiro' => $ahora->toDateString(),
                'estado' => 'activa',
                'cliente_id' => $cli->id,
                'aperturada_por' => $registradorPorBanco[$cli->banco_id],
                'fecha_apertura' => $ahora,
                'created_at' => $ahora,
                'updated_at' => $ahora,
            ];

            if (count($loteCuentas) === 200) {
                DB::table('cuentas')->insert($loteCuentas);
                $loteCuentas = [];
            }
        }

        if (! empty($loteCuentas)) {
            DB::table('cuentas')->insert($loteCuentas);
        }

        $tiempoMs = round((microtime(true) - $inicio) * 1000, 2);
        $totalClientes = DB::table('clientes')->count();
        $totalCuentas = DB::table('cuentas')->count();

        $this->command?->info("✅ Carga masiva completada en {$tiempoMs} ms. Total en BD: {$totalClientes} clientes y {$totalCuentas} cuentas.");
    }
}
