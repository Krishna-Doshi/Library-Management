<template>
    <div class="container">
        <h1 class="title">Logout</h1>
        <p>You have been logged out successfully.</p>
        <router-link to="/login" class="text-blue-600">Login Again</router-link>
    </div>
</template>

<script setup>
import { onMounted } from 'vue';

onMounted(() => {
    localStorage.removeItem('role');
    localStorage.removeItem('token');
});
</script>