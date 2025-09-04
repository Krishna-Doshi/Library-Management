<template>
  <div class="p-6">
    <h2 class="text-xl font-bold mb-4">Users</h2>
    <table class="table-auto border-collapse border border-gray-300 w-full">
      <thead class="bg-gray-200">
        <tr>
          <th class="border px-4 py-2">ID</th>
          <th class="border px-4 py-2">Username</th>
          <th class="border px-4 py-2">Email</th>
          <th class="border px-4 py-2">Role</th>
          <th class="border px-4 py-2">Borrowed Books</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="user in users" :key="user.id">
          <td class="border px-4 py-2">{{ user.id }}</td>
          <td class="border px-4 py-2">{{ user.username }}</td>
          <td class="border px-4 py-2">{{ user.email }}</td>
          <td class="border px-4 py-2">{{ user.role }}</td>
          <td class="border px-4 py-2">{{ user.borrowed_books_count }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import api from "@/api/axios"; // assuming you have an axios instance here

const users = ref([]);

async function getUsers() {
  try {
    const res = await api.get("/admin/users");
    users.value = res.data;
  } catch (err) {
    console.error("Error fetching users:", err);
  }
}

onMounted(() => {
  getUsers();
});
</script>
