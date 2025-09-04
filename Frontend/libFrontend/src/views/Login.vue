<template>
    <div class="login-container">
        <h1>Login</h1>
        <FormKit
            type="form"
            :actions="false"
        >
            <div class="form-field">
                <label for="username">UserName</label>
                <FormKit
                    id="username"
                    type="text"
                    v-model="user.username"
                    placeholder="Enter your username"
                    validation="required"
                    input-class="rounded-input"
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
                    input-class="rounded-input"
                />
            </div>
        </FormKit>

        <Button class="login-btn" @click="login">Login</Button>
    </div>
</template>

<script setup>
import { ref } from 'vue';
import axios from '@/api/axios';
import { useRouter } from 'vue-router';
import Button from 'primevue/button';

const router = useRouter();

const user = ref({
    username: '',
    password: ''
});

const login = () => {
    console.log(user.value);
    axios.post('/auth/login', user.value)
        .then(response => {
            // Assuming response.data contains { token, role }
            localStorage.setItem('token', response.data.access_token);
            localStorage.setItem('role', response.data.role);
            console.log('Login successful:', response.data);
            router.push('/books');
        })
        .catch(error => {
            console.error('Login failed:', error);
        });
};
</script>

<style scoped>
.login-container {
    max-width: 400px;
    margin: 40px auto;
    padding: 32px 24px;
    background: #837070;
    border-radius: 20px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.08);
    display: flex;
    flex-direction: column;
    align-items: center; /* Center horizontally */
    justify-content: center; /* Center vertically */
    text-align: center; /* Center text */
}

.form-field {
    margin-bottom: 20px;
    display: flex;
    flex-direction: column;
    align-items: center; /* Center form fields horizontally */
    width: 100%;
}

.form-field label {
    margin-bottom: 8px;
    font-weight: 500;
    text-align: center; /* Center label text */
}

.rounded-input {
    border-radius: 12px !important;
    border: 1px solid #af9595;
    padding: 10px 14px;
    font-size: 16px;
    outline: none;
    transition: border-color 0.2s;
    width: 100%;
    box-sizing: border-box;
    text-align: center; /* Center input text */
}

.rounded-input:focus {
    border-color: #3f51b5;
}

.login-btn {
    border-radius: 12px;
    width: 50%; /* Make button wider for better centering */
    margin: 10px auto 0 auto;
    border: 1px solid #140c0c;
    background: #5f4b4b;
    display: block;
    text-align: center;
}
</style>

