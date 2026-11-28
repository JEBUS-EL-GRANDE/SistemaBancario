<script setup lang="ts">
import InputError from '@/components/InputError.vue';
import { Head, Link, useForm } from '@inertiajs/vue3';
import { ArrowLeft, Check, CheckCircle2, Copy, KeyRound, LoaderCircle, Mail, ShieldAlert, Sparkles } from 'lucide-vue-next';
import { ref } from 'vue';

const props = defineProps<{
    status?: string;
    codigoTemporal?: string;
    emailRecuperado?: string;
}>();

const form = useForm({
    email: '',
});

const copiado = ref(false);

const copiarCodigo = () => {
    if (props.codigoTemporal) {
        navigator.clipboard.writeText(props.codigoTemporal);
        copiado.value = true;
        setTimeout(() => {
            copiado.value = false;
        }, 2000);
    }
};

const submit = () => {
    form.post(route('password.email'));
};
</script>

<template>
    <div class="min-h-screen bg-slate-950 text-slate-100 flex flex-col justify-center items-center p-4 sm:p-6 relative overflow-hidden">
        <Head title="Recuperar Contraseña — Sistema Bancario" />

        <!-- Efectos de fondo difuminados -->
        <div class="absolute -top-40 -right-40 w-96 h-96 bg-blue-600/15 rounded-full blur-3xl pointer-events-none" />
        <div class="absolute -bottom-40 -left-40 w-96 h-96 bg-emerald-600/15 rounded-full blur-3xl pointer-events-none" />

        <!-- Contenedor Principal -->
        <div class="w-full max-w-md relative z-10">
            <!-- Cabecera Institucional -->
            <div class="text-center mb-8">
                <div class="inline-flex items-center justify-center w-16 h-16 rounded-2xl bg-gradient-to-tr from-blue-600 to-indigo-600 shadow-xl shadow-blue-500/25 mb-4 border border-blue-400/30">
                    <KeyRound class="w-8 h-8 text-white" />
                </div>
                <h1 class="text-2xl sm:text-3xl font-extrabold tracking-tight text-white mb-2">
                    Recuperación de Contraseña
                </h1>
                <p class="text-sm text-slate-400 max-w-sm mx-auto">
                    Sistema Bancario Modular de Alta Seguridad (Multi-Tenant).
                </p>
            </div>

            <!-- Tarjeta de Formulario y Código -->
            <div class="bg-slate-900/90 backdrop-blur-xl border border-slate-800 rounded-3xl p-6 sm:p-8 shadow-2xl shadow-black/50 space-y-6">
                <!-- Bloque de Código Temporal Generado Exitosamente -->
                <div v-if="codigoTemporal" class="p-5 rounded-2xl bg-gradient-to-b from-emerald-950/80 to-slate-900 border border-emerald-500/50 shadow-xl shadow-emerald-950/30 space-y-4">
                    <div class="flex items-center gap-2 text-emerald-400 font-bold text-xs uppercase tracking-wider">
                        <CheckCircle2 class="w-4 h-4 shrink-0" />
                        <span>Código / Contraseña Temporal Activa</span>
                    </div>

                    <div class="text-center bg-slate-950 p-4 rounded-xl border border-emerald-500/40 relative">
                        <span class="text-[10px] text-slate-400 block mb-1 uppercase font-semibold">Tu nueva contraseña de ingreso es:</span>
                        <div class="text-2xl sm:text-3xl font-mono font-black text-emerald-300 tracking-widest select-all">
                            {{ codigoTemporal }}
                        </div>
                        <button
                            type="button"
                            @click="copiarCodigo"
                            class="mt-2.5 inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-emerald-900/40 hover:bg-emerald-900/70 border border-emerald-500/40 text-emerald-200 text-xs font-semibold transition-all"
                        >
                            <Check v-if="copiado" class="w-3.5 h-3.5 text-emerald-400" />
                            <Copy v-else class="w-3.5 h-3.5 text-emerald-300" />
                            <span>{{ copiado ? '¡Copiado!' : 'Copiar Contraseña' }}</span>
                        </button>
                    </div>

                    <p class="text-xs text-slate-300 text-center leading-relaxed">
                        Este código ya quedó guardado como tu contraseña oficial en la base de datos y se envió a <span class="font-bold text-emerald-400">{{ emailRecuperado }}</span>.
                    </p>

                    <Link
                        :href="route('login')"
                        class="w-full py-3.5 px-4 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 text-white font-bold text-sm tracking-wide shadow-lg shadow-emerald-500/25 transition-all flex items-center justify-center gap-2 text-center"
                    >
                        <span>Ir a Iniciar Sesión Ahora</span>
                    </Link>
                </div>

                <!-- Formulario de Solicitud de Código -->
                <form v-else @submit.prevent="submit" class="space-y-5">
                    <p class="text-xs text-slate-400">
                        Ingresa el correo electrónico que registraste en el sistema bancario para generar tu código de acceso temporal.
                    </p>

                    <div>
                        <label for="email" class="block text-xs font-bold text-slate-300 uppercase tracking-wider mb-2">
                            Correo Electrónico Registrado
                        </label>
                        <div class="relative">
                            <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-500">
                                <Mail class="w-4 h-4" />
                            </div>
                            <input
                                id="email"
                                v-model="form.email"
                                type="email"
                                required
                                autofocus
                                placeholder="benjaminyucraauca@gmail.com"
                                class="w-full pl-10 pr-4 py-3 bg-slate-950/80 border border-slate-700 rounded-xl text-slate-100 placeholder-slate-500 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all"
                            />
                        </div>
                        <InputError :message="form.errors.email" class="mt-2" />
                    </div>

                    <button
                        type="submit"
                        :disabled="form.processing"
                        class="w-full py-3.5 px-4 rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-bold text-sm tracking-wide shadow-lg shadow-blue-500/20 transition-all flex items-center justify-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed hover:scale-[1.01] active:scale-[0.99]"
                    >
                        <LoaderCircle v-if="form.processing" class="w-4 h-4 animate-spin" />
                        <span>Generar Contraseña Temporal</span>
                    </button>
                </form>

                <!-- Pie de tarjeta: Volver a login -->
                <div class="pt-4 border-t border-slate-800 text-center">
                    <Link
                        :href="route('login')"
                        class="inline-flex items-center gap-1.5 text-xs font-semibold text-slate-400 hover:text-white transition-colors"
                    >
                        <ArrowLeft class="w-3.5 h-3.5" />
                        <span>Volver a Iniciar Sesión</span>
                    </Link>
                </div>
            </div>

            <!-- Footer de Seguridad -->
            <div class="mt-6 text-center text-xs text-slate-500 flex items-center justify-center gap-1.5">
                <ShieldAlert class="w-3.5 h-3.5 text-slate-400" />
                <span>Protegido con políticas de seguridad bancaria y cifrado SHA-256</span>
            </div>
        </div>
    </div>
</template>
