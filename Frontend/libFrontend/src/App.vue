<template>
  <div>

   <div class="min-h-screen bg-gray-100">
    <nav class="p-4 bg-white shadow flex gap-4">
      <router-link to="/" class="text-blue-600">Home</router-link>
      <router-link to="/books" class="text-blue-600" v-if="token">Books</router-link>
      <router-link to="/add-books" class="text-blue-600" v-if="user==='admin'">Add Books</router-link>
      <router-link to="/users" class="text-blue-600" v-if="user==='admin'">List Of Users</router-link>
      <router-link to="/borrowed" class="text-blue-600" v-if="user==='admin'">Books Borrowed By Users</router-link>
      <router-link to="/borrowedBooks" class="text-blue-600" v-if="user==='user'">Borrowed Books</router-link>
      <router-link to="/logout" class="text-blue-600" v-if="token">Logout</router-link>
    </nav>

    <!-- This is where routes load -->
    <router-view />
  </div>
  </div>
</template>

<script setup>
const user = localStorage.getItem('role');
const token = localStorage.getItem('token');
</script>
