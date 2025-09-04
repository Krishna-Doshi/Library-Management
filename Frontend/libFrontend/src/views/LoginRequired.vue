<template>
  <div class="flex flex-col items-center justify-center min-h-screen bg-gray-100">
    <h1 class="text-2xl font-bold mb-4">You need to log in first</h1>
    <router-link 
      to="/login" 
      class="bg-blue-500 text-white px-4 py-2 rounded-lg hover:bg-blue-600"
    >
      Go to Login
    </router-link>
  </div>
</template>
