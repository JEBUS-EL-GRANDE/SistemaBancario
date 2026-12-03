<script setup lang="ts">
import AppLayout from '@/layouts/AppLayout.vue';
import { type BreadcrumbItem } from '@/types';
import { Head, Link, useForm } from '@inertiajs/vue3';
import { ArrowLeft, Building2, Check, Palette, ShieldCheck } from 'lucide-vue-next';

const breadcrumbs: BreadcrumbItem[] = [
    { title: 'Dashboard', href: '/dashboard' },
    { title: 'Instituciones Bancarias', href: '/bancos' },
    { title: 'Registrar Banco', href: '/bancos/create' },
];

const coloresSugeridos = [
    { nombre: 'Azul Corporativo', hex: '#1E3A8A' },
    { nombre: 'Verde Esmeralda', hex: '#047857' },
    { nombre: 'Ámbar Dorado', hex: '#D97706' },
    { nombre: 'Rojo Institucional', hex: '#B91C1C' },
    { nombre: 'Índigo Profundo', hex: '#4338CA' },
    { nombre: 'Teal Financiero', hex: '#0F766E' },
];

const form = useForm({
    nombre: '',
    codigo: '',
    sigla: '',
    color_primario: '#1E3A8A',
    nit: '',
    direccion: '',
    telefono: '',
    estado: 'activo',
    crear_admin: true,
    admin_name: '',
    admin_apellidos: '',
    admin_username: '',
    admin_email: '',
    admin_password: '',
});

const submit = () => {
    form.post('/bancos');
};
</script>

<template>
    <AppLayout :breadcrumbs="breadcrumbs">
        <Head title="Registrar Nueva Institución Bancaria" />

        <div class="mx-auto max-w-4xl space-y-6 p-4 sm:p-6 lg:p-8">
            <!-- Header -->
            <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
                <div>
                    <h1 class="text-2xl font-bold tracking-tight text-slate-900 dark:text-white flex items-center gap-2.5">
                        <Building2 class="h-7 w-7 text-indigo-500" />
                        Registrar Nueva Institución Bancaria
                    </h1>
                    <p class="text-sm text-slate-500 dark:text-slate-400 mt-1">
                        Crea un nuevo inquilino (Tenant) con datos completamente aislados dentro del core bancario.
                    </p>
                </div>
                <Link
                    href="/bancos"
                    class="inline-flex items-center gap-2 rounded-xl bg-slate-800 px-3.5 py-2 text-sm font-medium text-white hover:bg-slate-700 transition-all self-start"
                >
                    <ArrowLeft class="h-4 w-4" />
                    Volver
                </Link>
            </div>

            <!-- Vista Previa Corporativa -->
            <div class="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/60 p-5 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 shadow-sm">
                <div class="flex items-center gap-4">
                    <div
                        class="flex h-12 w-12 items-center justify-center rounded-xl text-sm font-extrabold text-white shadow-md transition-colors"
                        :style="{ backgroundColor: form.color_primario }"
                    >
                        {{ (form.codigo || 'BNB').toUpperCase().substring(0, 3) }}
                    </div>
                    <div>
                        <div class="text-base font-bold text-slate-900 dark:text-white">
                            {{ form.nombre || 'Nombre de la Institución Bancaria' }}
                        </div>
                        <div class="text-xs text-slate-500 dark:text-slate-400">
                            {{ form.sigla || form.codigo.toUpperCase() || 'SIGLA' }} • Código: {{ form.codigo.toUpperCase() || 'CÓDIGO' }}
                        </div>
                    </div>
                </div>
                <span class="inline-flex items-center gap-2 rounded-full border border-emerald-500/30 bg-emerald-500/10 px-3 py-1 text-xs font-semibold text-emerald-700 dark:text-emerald-400 self-start sm:self-center">
                    🏦 {{ form.nombre || 'Nuevo Banco' }} ({{ (form.codigo || 'COD').toUpperCase() }})
                </span>
            </div>

            <!-- Formulario -->
            <div class="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/60 p-6 sm:p-8 shadow-sm">
                <form @submit.prevent="submit" class="space-y-8">
                    <!-- Datos de la Institución -->
                    <div class="space-y-5">
                        <h2 class="text-sm font-bold uppercase tracking-wider text-indigo-600 dark:text-indigo-400 border-b border-slate-200 dark:border-slate-800 pb-2">
                            1. Datos Generales de la Entidad Financiera
                        </h2>

                        <div class="grid grid-cols-1 gap-5 sm:grid-cols-2">
                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Nombre del Banco <span class="text-rose-500">*</span>
                                </label>
                                <input
                                    v-model="form.nombre"
                                    type="text"
                                    required
                                    placeholder="Ej. Banco Nacional de Bolivia"
                                    class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                                <p v-if="form.errors.nombre" class="mt-1 text-xs text-rose-500">{{ form.errors.nombre }}</p>
                            </div>

                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Código Único (Tenant ID) <span class="text-rose-500">*</span>
                                </label>
                                <input
                                    v-model="form.codigo"
                                    type="text"
                                    required
                                    maxlength="10"
                                    placeholder="Ej. BNB, BGAN, FIE"
                                    class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm font-mono uppercase text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                                <p v-if="form.errors.codigo" class="mt-1 text-xs text-rose-500">{{ form.errors.codigo }}</p>
                            </div>

                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Sigla / Razón Social Corta
                                </label>
                                <input
                                    v-model="form.sigla"
                                    type="text"
                                    maxlength="20"
                                    placeholder="Ej. BNB S.A."
                                    class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                                <p v-if="form.errors.sigla" class="mt-1 text-xs text-rose-500">{{ form.errors.sigla }}</p>
                            </div>

                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    NIT Institucional
                                </label>
                                <input
                                    v-model="form.nit"
                                    type="text"
                                    placeholder="Ej. 1020304088"
                                    class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm font-mono text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                            </div>

                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Teléfono de Atención
                                </label>
                                <input
                                    v-model="form.telefono"
                                    type="text"
                                    placeholder="Ej. 800-10-7878"
                                    class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                            </div>

                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Estado Operativo <span class="text-rose-500">*</span>
                                </label>
                                <select
                                    v-model="form.estado"
                                    class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                >
                                    <option value="activo">Activo</option>
                                    <option value="inactivo">Inactivo</option>
                                </select>
                            </div>

                            <div class="sm:col-span-2">
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Dirección de Oficina Central
                                </label>
                                <input
                                    v-model="form.direccion"
                                    type="text"
                                    placeholder="Ej. Av. Monseñor Rivero #345, Santa Cruz - Bolivia"
                                    class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                            </div>

                            <!-- Color Corporativo -->
                            <div class="sm:col-span-2">
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2 flex items-center gap-1.5">
                                    <Palette class="h-3.5 w-3.5 text-indigo-500" />
                                    Color Corporativo Primario <span class="text-rose-500">*</span>
                                </label>
                                <div class="flex flex-wrap items-center gap-3">
                                    <input
                                        v-model="form.color_primario"
                                        type="color"
                                        class="h-10 w-14 cursor-pointer rounded-lg border border-slate-300 dark:border-slate-700 bg-transparent p-1"
                                    />
                                    <input
                                        v-model="form.color_primario"
                                        type="text"
                                        class="w-28 rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-3 py-2 text-sm font-mono text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                    />
                                    <div class="flex flex-wrap gap-2">
                                        <button
                                            v-for="color in coloresSugeridos"
                                            :key="color.hex"
                                            type="button"
                                            @click="form.color_primario = color.hex"
                                            :title="color.nombre"
                                            class="h-7 w-7 rounded-full border-2 transition-transform hover:scale-110 cursor-pointer"
                                            :class="form.color_primario.toLowerCase() === color.hex.toLowerCase() ? 'border-slate-900 dark:border-white scale-110' : 'border-transparent'"
                                            :style="{ backgroundColor: color.hex }"
                                        />
                                    </div>
                                </div>
                                <p v-if="form.errors.color_primario" class="mt-1 text-xs text-rose-500">{{ form.errors.color_primario }}</p>
                            </div>
                        </div>
                    </div>

                    <!-- Administrador Inicial Opcional -->
                    <div class="space-y-5 pt-4 border-t border-slate-200 dark:border-slate-800">
                        <label class="flex items-start gap-3 cursor-pointer">
                            <input
                                v-model="form.crear_admin"
                                type="checkbox"
                                class="mt-1 h-4 w-4 rounded border-slate-300 text-indigo-600 focus:ring-indigo-500"
                            />
                            <div>
                                <span class="text-sm font-bold text-slate-900 dark:text-white flex items-center gap-1.5">
                                    <ShieldCheck class="h-4 w-4 text-emerald-500" />
                                    Crear Administrador inicial para este banco
                                </span>
                                <span class="block text-xs text-slate-500 dark:text-slate-400">
                                    Permite crear de inmediato la cuenta administradora que gestionará las sucursales, cajeros y clientes de esta institución.
                                </span>
                            </div>
                        </label>

                        <div v-if="form.crear_admin" class="grid grid-cols-1 gap-5 sm:grid-cols-2 rounded-2xl bg-slate-50 dark:bg-slate-950/50 p-5 border border-slate-200 dark:border-slate-800">
                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Nombre del Administrador <span class="text-rose-500">*</span>
                                </label>
                                <input
                                    v-model="form.admin_name"
                                    type="text"
                                    :required="form.crear_admin"
                                    placeholder="Ej. Andrea"
                                    class="w-full rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                                <p v-if="form.errors.admin_name" class="mt-1 text-xs text-rose-500">{{ form.errors.admin_name }}</p>
                            </div>

                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Apellidos
                                </label>
                                <input
                                    v-model="form.admin_apellidos"
                                    type="text"
                                    placeholder="Ej. Morales Paz"
                                    class="w-full rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                            </div>

                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Usuario (Login) <span class="text-rose-500">*</span>
                                </label>
                                <input
                                    v-model="form.admin_username"
                                    type="text"
                                    :required="form.crear_admin"
                                    placeholder="Ej. admin_bnb"
                                    class="w-full rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm font-mono text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                                <p v-if="form.errors.admin_username" class="mt-1 text-xs text-rose-500">{{ form.errors.admin_username }}</p>
                            </div>

                            <div>
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Correo Electrónico <span class="text-rose-500">*</span>
                                </label>
                                <input
                                    v-model="form.admin_email"
                                    type="email"
                                    :required="form.crear_admin"
                                    placeholder="admin_bnb@bancosistema.bo"
                                    class="w-full rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                                <p v-if="form.errors.admin_email" class="mt-1 text-xs text-rose-500">{{ form.errors.admin_email }}</p>
                            </div>

                            <div class="sm:col-span-2">
                                <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                    Contraseña Inicial <span class="text-rose-500">*</span>
                                </label>
                                <input
                                    v-model="form.admin_password"
                                    type="password"
                                    :required="form.crear_admin"
                                    minlength="8"
                                    placeholder="Mínimo 8 caracteres seguros"
                                    class="w-full rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm font-mono text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                                />
                                <p v-if="form.errors.admin_password" class="mt-1 text-xs text-rose-500">{{ form.errors.admin_password }}</p>
                            </div>
                        </div>
                    </div>

                    <!-- Botones -->
                    <div class="flex items-center justify-end gap-3 pt-4 border-t border-slate-200 dark:border-slate-800">
                        <Link
                            href="/bancos"
                            class="rounded-xl px-5 py-2.5 text-sm font-semibold text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white"
                        >
                            Cancelar
                        </Link>
                        <button
                            type="submit"
                            :disabled="form.processing"
                            class="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-indigo-600 to-blue-600 px-6 py-2.5 text-sm font-semibold text-white shadow-lg shadow-indigo-500/20 hover:from-indigo-500 cursor-pointer disabled:opacity-50"
                        >
                            <Check class="h-4 w-4" />
                            {{ form.processing ? 'Registrando...' : 'Registrar Institución Bancaria' }}
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </AppLayout>
</template>
