<script setup lang="ts">
import InputError from '@/components/InputError.vue';
import { Head, Link, useForm } from '@inertiajs/vue3';
import { ArrowLeft, CheckCircle2, KeyRound, LoaderCircle, Mail, ShieldAlert, Sparkles } from 'lucide-vue-next';

defineProps<{
    status?: string;
    demoResetUrl?: string;
}>();

const form = useForm({
    email: '',
});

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
                    Sistema Bancario Modular de Alta Seguridad (Multi-Tenant). Ingresa tu correo para recibir las instrucciones de acceso.
                </p>
            </div>

            <!-- Tarjeta de Formulario -->
            <div class="bg-slate-900/90 backdrop-blur-xl border border-slate-800 rounded-3xl p-6 sm:p-8 shadow-2xl shadow-black/50">
                <!-- Alerta de éxito si se envió el correo -->
                <div v-if="status" class="mb-6 p-4 rounded-2xl bg-emerald-950/60 border border-emerald-500/40 text-emerald-200 text-xs sm:text-sm flex items-start gap-3">
                    <CheckCircle2 class="w-5 h-5 text-emerald-400 shrink-0 mt-0.5" />
                    <div>
                        <span class="font-bold block text-emerald-300">Solicitud procesada con éxito</span>
                        {{ status }}
                    </div>
                </div>

                <!-- Banner Especial de Demostración para Presentación ante el Docente -->
                <div v-if="demoResetUrl" class="mb-6 p-4 rounded-2xl bg-blue-950/60 border border-blue-500/50 text-blue-200 text-xs sm:text-sm">
                    <div class="flex items-center gap-2 text-blue-300 font-bold mb-1.5">
                        <Sparkles class="w-4 h-4 text-amber-400" />
                        <span>Modo Demostración / Presentación:</span>
                    </div>
                    <p class="text-slate-300 text-xs mb-3">
                        En entorno de prueba local se generó el enlace directo seguro para validación inmediata:
                    </p>
                    <a
                        :href="demoResetUrl"
                        class="inline-flex items-center justify-center gap-2 w-full px-4 py-2.5 rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-bold text-xs tracking-wide shadow-lg shadow-blue-500/25 transition-all"
                    >
                        <KeyRound class="w-4 h-4" />
                        Restablecer Contraseña Ahora (Demo)
                    </a>
                </div>

                <!-- Formulario -->
                <form @submit.prevent="submit" class="space-y-5">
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
                                placeholder="usuario@bancounion.com.bo"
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
                        <span>Enviar Enlace de Recuperación</span>
                    </button>
                </form>

                <!-- Pie de tarjeta: Volver a login -->
                <div class="mt-6 pt-5 border-t border-slate-800 text-center">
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
                <span>Protegido con políticas de seguridad ASFI y cifrado SHA-256</span>
            </div>
        </div>
    </div>
</template>
