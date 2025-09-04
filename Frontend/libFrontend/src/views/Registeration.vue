<template>
    <div class="register-container">
        <div class="register-box">
            <h1>Registration</h1>
            <FormKit
                type="form"
                :actions="false"
            >
                <div class="form-field">
                    <label for="username">Username</label>
                    <FormKit
                        id="username"
                        type="text"
                        v-model="user.username"
                        placeholder="Enter your username"
                        validation="required"
                    />
                </div>
                <div class="form-field">
                    <label for="email">Email</label>
                    <FormKit
                        id="email"
                        type="email"
                        v-model="user.email"
                        placeholder="Enter your email"
                        validation="required|email"
                    />
                </div>
                <div class="form-field">
                    <label for="password">Password</label>
                    <FormKit
                        id="password"
                        type="password"
                        v-model="user.password"
                        placeholder="Enter your password"
                        validation="required"
                    />
                </div>
                <div class="form-field">
                    <label for="confirmPassword">Confirm Password</label>
                    <FormKit
                        id="confirmPassword"
                        type="password"
                        v-model="user.confirmPassword"
                        placeholder="Confirm your password"
                        validation="required|same:password"
                    />
                </div>
            </FormKit>
            <div class="button-box">
                <Button @click="register" label="Register" />
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref } from 'vue';
import axios from '@/api/axios';
import Button from 'primevue/button';
import { useRouter } from 'vue-router';

const router = useRouter();

const user = ref({
    username: '',
    email: '',
    role: 'user',
    password: '',
    confirmPassword: ''
});

const register = () => {
    console.log(user.value);
    axios.post('/auth/register', user.value)
        .then(response => {
            console.log('Registration successful:', response.data);
            router.push('/login');
        })
        .catch(error => {
            console.error('Registration failed:', error);
        });
};
</script>

<style scoped>
.register-container {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    background: #757e88;
    border-radius: 20px;
}

.register-box {
    background: #c3a8a8;
    border-radius: 20px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.08);
    padding: 2rem 2.5rem;
    width: 350px;
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
}

h1 {
    text-align: center;
    margin-bottom: 1rem;
}

.form-field {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
    border-radius: 20px;
}

label {
    font-weight: 500;
    margin-bottom: 0.2rem;
    color: #333;
}

.button-box {
    display: flex;
    justify-content: center;
    margin-top: 1.5rem;
    background: #687a8d;
    border-radius: 30px;
    padding: 0.75rem;
}

:deep(.p-button) {
    border-radius: 20px !important;
    padding: 0.5rem 2rem !important;
    font-size: 1rem;
}
</style>