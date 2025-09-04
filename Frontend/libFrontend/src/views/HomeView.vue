<template>
  <div class="flex items-center justify-center min-h-[70vh]">
    <h1 class="text-4xl font-bold text-blue-600">
      📚 Library Management Frontend is Live!
    </h1>
    <p class="mt-4 text-lg text-gray-600">
      Welcome to the Library Management System. Please log in or register to continue.
    </p>
    <router-link to="/login" class="text-blue-500 hover:underline">
      Login
    </router-link>
    <span class="mx-2">|</span>
    <router-link to="/register" class="text-blue-500 hover:underline">
      Register
    </router-link>
  </div>
</template>