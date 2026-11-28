<script setup lang="ts">
import InputError from '@/components/InputError.vue';
import { Head, Link, useForm } from '@inertiajs/vue3';
import { ArrowLeft, Check, Eye, EyeOff, KeyRound, LoaderCircle, Lock, Mail, ShieldCheck } from 'lucide-vue-next';
import { ref } from 'vue';

interface Props {
    token: string;
    email: string;
}

const props = defineProps<Props>();

const showPassword = ref(false);
const showConfirmPassword = ref(false);

const form = useForm({
    token: props.token,
    email: props.email,
    password: '',
    password_confirmation: '',
});

const submit = () => {
    form.post(route('password.store'), {
        onFinish: () => {
            form.reset('password', 'password_confirmation');
        },
    });
};
</script>

<template>
    <div class="min-h-screen bg-slate-950 text-slate-100 flex flex-col justify-center items-center p-4 sm:p-6 relative overflow-hidden">
        <Head title="Restablecer Contraseña — Sistema Bancario" />

        <!-- Efectos de fondo difuminados -->
        <div class="absolute -top-40 -left-40 w-96 h-96 bg-indigo-600/15 rounded-full blur-3xl pointer-events-none" />
        <div class="absolute -bottom-40 -right-40 w-96 h-96 bg-blue-600/15 rounded-full blur-3xl pointer-events-none" />

        <!-- Contenedor Principal -->
        <div class="w-full max-w-md relative z-10">
            <!-- Cabecera Institucional -->
            <div class="text-center mb-8">
                <div class="inline-flex items-center justify-center w-16 h-16 rounded-2xl bg-gradient-to-tr from-emerald-600 to-teal-600 shadow-xl shadow-emerald-500/25 mb-4 border border-emerald-400/30">
                    <ShieldCheck class="w-8 h-8 text-white" />
                </div>
                <h1 class="text-2xl sm:text-3xl font-extrabold tracking-tight text-white mb-2">
                    Definir Nueva Contraseña
                </h1>
                <p class="text-sm text-slate-400 max-w-sm mx-auto">
                    Tu identidad bancaria ha sido validada. Ingresa tu nueva clave de acceso segura.
                </p>
            </div>

            <!-- Tarjeta de Formulario -->
            <div class="bg-slate-900/90 backdrop-blur-xl border border-slate-800 rounded-3xl p-6 sm:p-8 shadow-2xl shadow-black/50">
                <form @submit.prevent="submit" class="space-y-5">
                    <!-- Correo Electrónico (Solo Lectura) -->
                    <div>
                        <label for="email" class="block text-xs font-bold text-slate-300 uppercase tracking-wider mb-2">
                            Correo Electrónico Verificado
                        </label>
                        <div class="relative">
                            <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-500">
                                <Mail class="w-4 h-4" />
                            </div>
                            <input
                                id="email"
                                v-model="form.email"
                                type="email"
                                readonly
                                class="w-full pl-10 pr-4 py-3 bg-slate-950/50 border border-slate-800 rounded-xl text-slate-400 text-sm cursor-not-allowed select-none"
                            />
                        </div>
                        <InputError :message="form.errors.email" class="mt-2" />
                    </div>

                    <!-- Nueva Contraseña -->
                    <div>
                        <label for="password" class="block text-xs font-bold text-slate-300 uppercase tracking-wider mb-2">
                            Nueva Contraseña Bancaria
                        </label>
                        <div class="relative">
                            <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-500">
                                <Lock class="w-4 h-4" />
                            </div>
                            <input
                                id="password"
                                v-model="form.password"
                                :type="showPassword ? 'text' : 'password'"
                                required
                                autofocus
                                autocomplete="new-password"
                                placeholder="Mínimo 8 caracteres"
                                class="w-full pl-10 pr-11 py-3 bg-slate-950/80 border border-slate-700 rounded-xl text-slate-100 placeholder-slate-500 text-sm focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-all"
                            />
                            <button
                                type="button"
                                @click="showPassword = !showPassword"
                                class="absolute inset-y-0 right-0 pr-3.5 flex items-center text-slate-500 hover:text-slate-300 transition-colors"
                            >
                                <EyeOff v-if="showPassword" class="w-4 h-4" />
                                <Eye v-else class="w-4 h-4" />
                            </button>
                        </div>
                        <InputError :message="form.errors.password" class="mt-2" />
                    </div>

                    <!-- Confirmar Contraseña -->
                    <div>
                        <label for="password_confirmation" class="block text-xs font-bold text-slate-300 uppercase tracking-wider mb-2">
                            Confirmar Nueva Contraseña
                        </label>
                        <div class="relative">
                            <div class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-500">
                                <Lock class="w-4 h-4" />
                            </div>
                            <input
                                id="password_confirmation"
                                v-model="form.password_confirmation"
                                :type="showConfirmPassword ? 'text' : 'password'"
                                required
                                autocomplete="new-password"
                                placeholder="Repite tu nueva contraseña"
                                class="w-full pl-10 pr-11 py-3 bg-slate-950/80 border border-slate-700 rounded-xl text-slate-100 placeholder-slate-500 text-sm focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 transition-all"
                            />
                            <button
                                type="button"
                                @click="showConfirmPassword = !showConfirmPassword"
                                class="absolute inset-y-0 right-0 pr-3.5 flex items-center text-slate-500 hover:text-slate-300 transition-colors"
                            >
                                <EyeOff v-if="showConfirmPassword" class="w-4 h-4" />
                                <Eye v-else class="w-4 h-4" />
                            </button>
                        </div>
                        <InputError :message="form.errors.password_confirmation" class="mt-2" />
                    </div>

                    <!-- Requisitos de seguridad -->
                    <div class="p-3.5 rounded-xl bg-slate-950/60 border border-slate-800 text-xs text-slate-400 space-y-1">
                        <div class="flex items-center gap-1.5" :class="form.password.length >= 8 ? 'text-emerald-400 font-semibold' : 'text-slate-500'">
                            <Check class="w-3.5 h-3.5" />
                            <span>Mínimo 8 caracteres alfanuméricos</span>
                        </div>
                        <div class="flex items-center gap-1.5" :class="form.password && form.password === form.password_confirmation ? 'text-emerald-400 font-semibold' : 'text-slate-500'">
                            <Check class="w-3.5 h-3.5" />
                            <span>Las contraseñas coinciden exactamente</span>
                        </div>
                    </div>

                    <button
                        type="submit"
                        :disabled="form.processing"
                        class="w-full py-3.5 px-4 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 text-white font-bold text-sm tracking-wide shadow-lg shadow-emerald-500/20 transition-all flex items-center justify-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed hover:scale-[1.01] active:scale-[0.99]"
                    >
                        <LoaderCircle v-if="form.processing" class="w-4 h-4 animate-spin" />
                        <span>Actualizar Contraseña Bancaria</span>
                    </button>
                </form>

                <!-- Pie de tarjeta: Volver a login -->
                <div class="mt-6 pt-5 border-t border-slate-800 text-center">
                    <Link
                        :href="route('login')"
                        class="inline-flex items-center gap-1.5 text-xs font-semibold text-slate-400 hover:text-white transition-colors"
                    >
                        <ArrowLeft class="w-3.5 h-3.5" />
                        <span>Cancelar y volver al inicio</span>
                    </Link>
                </div>
            </div>
        </div>
    </div>
</template>
