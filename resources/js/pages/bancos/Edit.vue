<script setup lang="ts">
import AppLayout from '@/layouts/AppLayout.vue';
import { type BreadcrumbItem } from '@/types';
import { Head, Link, useForm } from '@inertiajs/vue3';
import { ArrowLeft, Check, Edit, Palette } from 'lucide-vue-next';

interface BancoItem {
    id: number;
    nombre: string;
    codigo: string;
    sigla: string | null;
    color_primario: string;
    nit: string | null;
    direccion: string | null;
    telefono: string | null;
    estado: 'activo' | 'inactivo';
    usuarios_count: number;
    clientes_count: number;
    cuentas_count: number;
}

const props = defineProps<{
    banco: BancoItem;
}>();

const breadcrumbs: BreadcrumbItem[] = [
    { title: 'Dashboard', href: '/dashboard' },
    { title: 'Instituciones Bancarias', href: '/bancos' },
    { title: `Editar ${props.banco.codigo}`, href: `/bancos/${props.banco.id}/edit` },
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
    nombre: props.banco.nombre,
    codigo: props.banco.codigo,
    sigla: props.banco.sigla || '',
    color_primario: props.banco.color_primario || '#1E3A8A',
    nit: props.banco.nit || '',
    direccion: props.banco.direccion || '',
    telefono: props.banco.telefono || '',
    estado: props.banco.estado,
});

const submit = () => {
    form.put(`/bancos/${props.banco.id}`);
};
</script>

<template>
    <AppLayout :breadcrumbs="breadcrumbs">
        <Head :title="`Editar Institución: ${banco.nombre}`" />

        <div class="mx-auto max-w-4xl space-y-6 p-4 sm:p-6 lg:p-8">
            <!-- Header -->
            <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
                <div>
                    <h1 class="text-2xl font-bold tracking-tight text-slate-900 dark:text-white flex items-center gap-2.5">
                        <Edit class="h-7 w-7 text-indigo-500" />
                        Editar Institución: {{ banco.nombre }}
                    </h1>
                    <p class="text-sm text-slate-500 dark:text-slate-400 mt-1">
                        {{ banco.usuarios_count }} usuarios • {{ banco.clientes_count }} clientes • {{ banco.cuentas_count }} cuentas registradas.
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

            <!-- Formulario -->
            <div class="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/60 p-6 sm:p-8 shadow-sm">
                <form @submit.prevent="submit" class="space-y-6">
                    <div class="grid grid-cols-1 gap-5 sm:grid-cols-2">
                        <div>
                            <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                Nombre del Banco <span class="text-rose-500">*</span>
                            </label>
                            <input
                                v-model="form.nombre"
                                type="text"
                                required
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
                                class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                            />
                        </div>

                        <div>
                            <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-300 mb-2">
                                NIT Institucional
                            </label>
                            <input
                                v-model="form.nit"
                                type="text"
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
                                class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2.5 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                            />
                        </div>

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
                            {{ form.processing ? 'Guardando...' : 'Guardar Cambios' }}
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </AppLayout>
</template>
