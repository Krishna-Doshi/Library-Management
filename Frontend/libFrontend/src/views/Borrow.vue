<template>
  <div class="p-6">
    <h2 class="text-xl font-bold mb-4">Borrowed Books</h2>
    <table class="table-auto border-collapse border border-gray-300 w-full">
      <thead class="bg-gray-200">
        <tr>
          <th class="border px-4 py-2">Borrow ID</th>
          <th class="border px-4 py-2">Book Title</th>
          <th class="border px-4 py-2">Author</th>
          <th class="border px-4 py-2">Borrowed By</th>
          <th class="border px-4 py-2">Borrowed At</th>
          <th class="border px-4 py-2">Returned At</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="borrow in borrows" :key="borrow.borrow_id">
          <td class="border px-4 py-2">{{ borrow.borrow_id }}</td>
          <td class="border px-4 py-2">{{ borrow.book_title }}</td>
          <td class="border px-4 py-2">{{ borrow.book_author }}</td>
          <td class="border px-4 py-2">{{ borrow.borrowed_by }}</td>
          <td class="border px-4 py-2">{{ formatDate(borrow.borrowed_at) }}</td>
          <td class="border px-4 py-2">
            <span v-if="borrow.returned_at">
              {{ formatDate(borrow.returned_at) }}
            </span>
            <span v-else class="text-red-500 font-semibold">Not Returned</span>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import api from "@/api/axios";

const borrows = ref([]);

async function getBorrowedBooks() {
  try {
    const res = await api.get("/admin/borrowed");
    borrows.value = res.data;
  } catch (err) {
    console.error("Error fetching borrowed books:", err);
  }
}

function formatDate(dateStr) {
  if (!dateStr) return "";
  return new Date(dateStr).toLocaleString(); // full date + time
}

onMounted(() => {
  getBorrowedBooks();
});
</script>
