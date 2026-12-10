<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Actualiza las restricciones CHECK de la tabla movimientos en PostgreSQL
     * para soportar desembolso_prestamo, transferencias y canal banca_web.
     */
    public function up(): void
    {
        if (DB::getDriverName() === 'pgsql') {
            DB::statement('ALTER TABLE movimientos DROP CONSTRAINT IF EXISTS movimientos_tipo_check');
            DB::statement('ALTER TABLE movimientos ALTER COLUMN tipo TYPE VARCHAR(50)');
            DB::statement("ALTER TABLE movimientos ADD CONSTRAINT movimientos_tipo_check CHECK (tipo IN ('deposito', 'retiro', 'pago_prestamo', 'desembolso', 'desembolso_prestamo', 'transferencia_debito', 'transferencia_credito', 'ajuste'))");

            DB::statement('ALTER TABLE movimientos DROP CONSTRAINT IF EXISTS movimientos_canal_check');
            DB::statement('ALTER TABLE movimientos ALTER COLUMN canal TYPE VARCHAR(30)');
            DB::statement("ALTER TABLE movimientos ADD CONSTRAINT movimientos_canal_check CHECK (canal IN ('ventanilla', 'banca_web', 'atm', 'sistema'))");
        } else {
            Schema::table('movimientos', function (Blueprint $table): void {
                $table->string('tipo', 50)->change();
                $table->string('canal', 30)->default('ventanilla')->change();
            });
        }
    }

    /**
     * Revierte las restricciones CHECK a su definición original.
     */
    public function down(): void
    {
        if (DB::getDriverName() === 'pgsql') {
            DB::statement('ALTER TABLE movimientos DROP CONSTRAINT IF EXISTS movimientos_tipo_check');
            DB::statement("ALTER TABLE movimientos ADD CONSTRAINT movimientos_tipo_check CHECK (tipo IN ('deposito', 'retiro', 'pago_prestamo', 'desembolso', 'ajuste'))");

            DB::statement('ALTER TABLE movimientos DROP CONSTRAINT IF EXISTS movimientos_canal_check');
            DB::statement("ALTER TABLE movimientos ADD CONSTRAINT movimientos_canal_check CHECK (canal IN ('ventanilla', 'atm', 'sistema'))");
        }
    }
};
