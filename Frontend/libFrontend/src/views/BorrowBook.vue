<template>
    <div>
        <h1 class="title">📚 Books Borrowed</h1>
         <table class="books-table">
            <thead>
                <tr>
                    <th>Title</th>
                    <th>Author</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="book in borrowedBooks" :key="book.book_id">
                    <td>{{ book.title }}</td>
                    <td>{{ book.author }}</td>
                    <td>
                        <!-- Borrow button (user only) -->
                        <button v-if="user === 'user'" class="action-btn edit"
                            @click="returnBook(book)">
                            Return
                        </button>
                    </td>
                </tr>
            </tbody>
        </table>
    </div>
    
</template>

<script setup>
import { onMounted, ref } from 'vue';
import api from '@/api/axios';

const borrowedRes = ref([]);
const borrowedBooks = ref([]);   // store IDs of borrowed books
const user = localStorage.getItem('role');
const token = localStorage.getItem('token');

async function booksBorrowed(){
    borrowedRes.value = await api.get('/borrow/booksBorrowed', {
        headers: { Authorization: `Bearer ${token}` }
    });
    console.log(borrowedRes.value.data);
    borrowedBooks.value = borrowedRes.value.data.map(book => ({
        borrow_id : book.id,
        book_id: book.book_id,
        title: book.title,
        author: book.author
    }));
}

function returnBook(book) {
    api.post(`/borrow/return/${book.book_id}`, {}, {
        headers: { Authorization: `Bearer ${token}` }
    })
     .then(() => {
      // ✅ Correct filter
      borrowedBooks.value = borrowedBooks.value.filter(
        (b) => b.book_id !== book.book_id
      );
    })
    .catch(error => {
        console.error('Return failed:', error);
    });
}

onMounted(async() => {
   await booksBorrowed();
});
</script>