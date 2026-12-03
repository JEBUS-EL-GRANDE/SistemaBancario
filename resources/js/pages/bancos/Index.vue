<script setup lang="ts">
import AppLayout from '@/layouts/AppLayout.vue';
import { type BreadcrumbItem } from '@/types';
import { Head, Link, router, usePage } from '@inertiajs/vue3';
import {
    Building2,
    CheckCircle2,
    Edit,
    Globe,
    Plus,
    Power,
    Search,
    Users,
    Wallet,
} from 'lucide-vue-next';
import { computed, ref, watch } from 'vue';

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

interface BancosPagination {
    data: BancoItem[];
    current_page: number;
    last_page: number;
    total: number;
    prev_page_url: string | null;
    next_page_url: string | null;
}

const props = defineProps<{
    bancos: BancosPagination;
    filters: { search?: string; estado?: string };
    resumen: {
        total_bancos: number;
        bancos_activos: number;
        bancos_inactivos: number;
    };
}>();

const page = usePage();
const flashSuccess = computed(() => (page.props.flash as { success?: string } | undefined)?.success);

const breadcrumbs: BreadcrumbItem[] = [
    { title: 'Dashboard', href: '/dashboard' },
    { title: 'Instituciones Bancarias', href: '/bancos' },
];

const search = ref(props.filters.search || '');
const estado = ref(props.filters.estado || '');

let timeout: number | null = null;
const filtrar = () => {
    if (timeout) {
        clearTimeout(timeout);
    }
    timeout = window.setTimeout(() => {
        router.get('/bancos', { search: search.value, estado: estado.value }, { preserveState: true, replace: true });
    }, 350);
};

watch([search, estado], filtrar);

const cambiarEstado = (banco: BancoItem, nuevoEstado: 'activo' | 'inactivo') => {
    const accion = nuevoEstado === 'activo' ? 'activar' : 'desactivar';
    if (confirm(`¿Desea ${accion} la institución bancaria '${banco.nombre}' (${banco.codigo})?`)) {
        router.post(`/bancos/${banco.id}/estado`, { estado: nuevoEstado });
    }
};
</script>

<template>
    <AppLayout :breadcrumbs="breadcrumbs">
        <Head title="Instituciones Bancarias (Multi-Tenant)" />

        <div class="space-y-6 p-4 sm:p-6 lg:p-8">
            <!-- Header -->
            <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
                <div>
                    <h1 class="text-2xl font-bold tracking-tight text-slate-900 dark:text-white flex items-center gap-2.5">
                        <Building2 class="h-7 w-7 text-indigo-500" />
                        Instituciones Bancarias (Multi-Banco)
                    </h1>
                    <p class="text-sm text-slate-500 dark:text-slate-400 mt-1">
                        Administración global de entidades financieras e inquilinos aislados en la plataforma.
                    </p>
                </div>
                <Link
                    href="/bancos/create"
                    class="inline-flex items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-indigo-600 to-blue-600 px-4 py-2.5 text-sm font-semibold text-white shadow-lg shadow-indigo-500/20 hover:from-indigo-500 hover:to-blue-500 transition-all cursor-pointer"
                >
                    <Plus class="h-4 w-4" />
                    Registrar Nueva Institución Bancaria
                </Link>
            </div>

            <!-- Alerta de éxito -->
            <div
                v-if="flashSuccess"
                class="flex items-center gap-3 rounded-2xl border border-emerald-500/30 bg-emerald-500/10 px-4 py-3 text-sm font-medium text-emerald-700 dark:text-emerald-300"
            >
                <CheckCircle2 class="h-5 w-5 text-emerald-500 shrink-0" />
                <span>{{ flashSuccess }}</span>
            </div>

            <!-- Tarjetas de Resumen -->
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
                <div class="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/60 p-5 shadow-sm">
                    <div class="flex items-center justify-between">
                        <span class="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">Total Instituciones</span>
                        <Globe class="h-5 w-5 text-indigo-500" />
                    </div>
                    <p class="mt-2 text-3xl font-extrabold text-slate-900 dark:text-white">{{ resumen.total_bancos }}</p>
                </div>
                <div class="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/60 p-5 shadow-sm">
                    <div class="flex items-center justify-between">
                        <span class="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">Bancos Activos</span>
                        <CheckCircle2 class="h-5 w-5 text-emerald-500" />
                    </div>
                    <p class="mt-2 text-3xl font-extrabold text-emerald-600 dark:text-emerald-400">{{ resumen.bancos_activos }}</p>
                </div>
                <div class="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/60 p-5 shadow-sm">
                    <div class="flex items-center justify-between">
                        <span class="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">Bancos Inactivos</span>
                        <Power class="h-5 w-5 text-amber-500" />
                    </div>
                    <p class="mt-2 text-3xl font-extrabold text-amber-600 dark:text-amber-400">{{ resumen.bancos_inactivos }}</p>
                </div>
            </div>

            <!-- Filtros -->
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 rounded-2xl bg-white dark:bg-slate-900/60 p-4 border border-slate-200 dark:border-slate-800 shadow-sm">
                <div class="relative sm:col-span-2">
                    <Search class="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                    <input
                        v-model="search"
                        type="text"
                        placeholder="Buscar por nombre, código (BUN, BMSC), sigla o NIT..."
                        class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 pl-9 pr-4 py-2 text-sm text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:border-indigo-500"
                    />
                </div>
                <div>
                    <select
                        v-model="estado"
                        class="w-full rounded-xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-700/80 px-4 py-2 text-sm text-slate-900 dark:text-white focus:outline-none focus:border-indigo-500"
                    >
                        <option value="">Todos los estados</option>
                        <option value="activo">Activos</option>
                        <option value="inactivo">Inactivos</option>
                    </select>
                </div>
            </div>

            <!-- Tabla de Instituciones Bancarias -->
            <div class="rounded-2xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900/50 backdrop-blur-sm overflow-hidden shadow-sm">
                <div class="overflow-x-auto">
                    <table class="w-full text-left text-sm text-slate-700 dark:text-slate-300">
                        <thead class="bg-slate-50 dark:bg-slate-950/60 text-xs uppercase tracking-wider text-slate-500 dark:text-slate-400 border-b border-slate-200 dark:border-slate-800">
                            <tr>
                                <th class="px-6 py-4 font-semibold">Entidad Bancaria</th>
                                <th class="px-6 py-4 font-semibold">Código</th>
                                <th class="px-6 py-4 font-semibold">NIT / Contacto</th>
                                <th class="px-6 py-4 font-semibold text-center">Usuarios</th>
                                <th class="px-6 py-4 font-semibold text-center">Clientes</th>
                                <th class="px-6 py-4 font-semibold text-center">Cuentas</th>
                                <th class="px-6 py-4 font-semibold">Estado</th>
                                <th class="px-6 py-4 font-semibold text-right">Acciones</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-slate-200/80 dark:divide-slate-800/80">
                            <tr v-for="b in bancos.data" :key="b.id" class="hover:bg-slate-50/80 dark:hover:bg-slate-800/40 transition-colors">
                                <td class="px-6 py-4">
                                    <div class="flex items-center gap-3">
                                        <div
                                            class="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl text-xs font-extrabold text-white shadow-sm"
                                            :style="{ backgroundColor: b.color_primario || '#1E40AF' }"
                                        >
                                            {{ b.codigo.substring(0, 3) }}
                                        </div>
                                        <div>
                                            <div class="font-bold text-slate-900 dark:text-white">{{ b.nombre }}</div>
                                            <div class="text-xs text-slate-500 dark:text-slate-400">{{ b.sigla || b.codigo }}</div>
                                        </div>
                                    </div>
                                </td>
                                <td class="px-6 py-4">
                                    <span class="inline-flex items-center rounded-lg bg-slate-100 dark:bg-slate-800 px-2.5 py-1 font-mono text-xs font-bold text-slate-800 dark:text-slate-200">
                                        {{ b.codigo }}
                                    </span>
                                </td>
                                <td class="px-6 py-4 text-xs">
                                    <div class="font-medium text-slate-700 dark:text-slate-300">NIT: {{ b.nit || 'No registrado' }}</div>
                                    <div class="text-slate-500 dark:text-slate-400">{{ b.telefono || 'Sin teléfono' }}</div>
                                </td>
                                <td class="px-6 py-4 text-center">
                                    <span class="inline-flex items-center gap-1 font-semibold text-slate-700 dark:text-slate-200">
                                        <Users class="h-3.5 w-3.5 text-indigo-500" />
                                        {{ b.usuarios_count }}
                                    </span>
                                </td>
                                <td class="px-6 py-4 text-center font-semibold text-slate-700 dark:text-slate-200">
                                    {{ b.clientes_count }}
                                </td>
                                <td class="px-6 py-4 text-center">
                                    <span class="inline-flex items-center gap-1 font-semibold text-slate-700 dark:text-slate-200">
                                        <Wallet class="h-3.5 w-3.5 text-emerald-500" />
                                        {{ b.cuentas_count }}
                                    </span>
                                </td>
                                <td class="px-6 py-4">
                                    <span
                                        :class="{
                                            'bg-emerald-500/15 text-emerald-700 dark:text-emerald-300 border-emerald-500/30': b.estado === 'activo',
                                            'bg-amber-500/15 text-amber-700 dark:text-amber-300 border-amber-500/30': b.estado === 'inactivo',
                                        }"
                                        class="rounded-full border px-2.5 py-0.5 text-xs font-semibold uppercase"
                                    >
                                        {{ b.estado }}
                                    </span>
                                </td>
                                <td class="px-6 py-4 text-right">
                                    <div class="flex items-center justify-end gap-1.5">
                                        <Link
                                            :href="`/bancos/${b.id}/edit`"
                                            class="inline-flex items-center gap-1 rounded-lg bg-slate-800 hover:bg-slate-700 px-2.5 py-1.5 text-xs font-medium text-white transition-colors"
                                        >
                                            <Edit class="h-3.5 w-3.5" />
                                            Editar
                                        </Link>
                                        <button
                                            v-if="b.estado === 'activo'"
                                            @click="cambiarEstado(b, 'inactivo')"
                                            class="rounded-lg bg-amber-500/10 hover:bg-amber-500/20 px-2 py-1.5 text-xs font-medium text-amber-600 dark:text-amber-400 border border-amber-500/30 cursor-pointer"
                                            title="Desactivar institución"
                                        >
                                            <Power class="h-3.5 w-3.5" />
                                        </button>
                                        <button
                                            v-else
                                            @click="cambiarEstado(b, 'activo')"
                                            class="rounded-lg bg-emerald-500/10 hover:bg-emerald-500/20 px-2 py-1.5 text-xs font-medium text-emerald-600 dark:text-emerald-400 border border-emerald-500/30 cursor-pointer"
                                            title="Activar institución"
                                        >
                                            <Power class="h-3.5 w-3.5" />
                                        </button>
                                    </div>
                                </td>
                            </tr>
                            <tr v-if="bancos.data.length === 0">
                                <td colspan="8" class="px-6 py-10 text-center text-sm text-slate-500 dark:text-slate-400">
                                    No se encontraron instituciones bancarias con los filtros seleccionados.
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <!-- Paginación -->
                <div v-if="bancos.last_page > 1" class="flex items-center justify-between px-6 py-4 border-t border-slate-200 dark:border-slate-800 bg-slate-50/50 dark:bg-slate-950/40">
                    <div class="text-xs text-slate-500 dark:text-slate-400">
                        Página {{ bancos.current_page }} de {{ bancos.last_page }} ({{ bancos.total }} instituciones)
                    </div>
                    <div class="flex gap-2">
                        <Link
                            v-if="bancos.prev_page_url"
                            :href="bancos.prev_page_url"
                            class="rounded-lg bg-slate-800 px-3 py-1.5 text-xs font-medium text-white hover:bg-slate-700"
                        >
                            Anterior
                        </Link>
                        <Link
                            v-if="bancos.next_page_url"
                            :href="bancos.next_page_url"
                            class="rounded-lg bg-slate-800 px-3 py-1.5 text-xs font-medium text-white hover:bg-slate-700"
                        >
                            Siguiente
                        </Link>
                    </div>
                </div>
            </div>
        </div>
    </AppLayout>
</template>
