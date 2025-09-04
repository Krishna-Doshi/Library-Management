<template>
    <div class="container">
        <h1 class="title">📚 Books</h1>

        <!-- Notification -->
        <div v-if="notification" class="notification">
            {{ notification }}
        </div>

        <table class="books-table">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Title</th>
                    <th>Author</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="book in books" :key="book.id">
                    <td>{{ book.id }}</td>
                    <td>{{ book.title }}</td>
                    <td>{{ book.author }}</td>
                    <td>
                        <button class="action-btn edit" @click="editBook(book)" v-if="user === 'admin'">
                            Edit
                        </button>
                        <button class="action-btn delete" @click="deleteBook(book.id)" v-if="user === 'admin'">
                            Delete
                        </button>

                        <!-- Borrow button (user only) -->
                        <button v-if="user === 'user'" class="action-btn edit" :disabled="borrowedBooks.includes(book.id)"
                            @click="borrowBook(book)">
                            Borrow
                        </button>
                    </td>
                </tr>
            </tbody>
        </table>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api from '@/api/axios';
import { useRouter } from 'vue-router';

const user = localStorage.getItem('role');
const token = localStorage.getItem('token');

const books = ref([]);
const borrowedBooks = ref([]);   // store IDs of borrowed books
const notification = ref("");    // for borrow limit message

const fetchBooks = async () => {
    try {
        const response = await api.get('/books', {
            headers: { Authorization: `Bearer ${token}` }
        });
        books.value = response.data;

        // fetch borrowed books for this user
        const borrowedRes = await api.get('/borrow/booksBorrowed', {
            headers: { Authorization: `Bearer ${token}` }
        });
        borrowedBooks.value = borrowedRes.data.map(b => b.book_id);
    } catch (error) {
        console.error('Error fetching books:', error);
    }
};

const router = useRouter();

const editBook = (book) => {
    router.push({ name: 'add-books', query: { id: book.id } });
};

const deleteBook = async (id) => {
    if (confirm('Are you sure you want to delete this book?')) {
        try {
            await api.delete(`/books/${id}`, {
                headers: { Authorization: `Bearer ${token}` }
            });
            books.value = books.value.filter(b => b.id !== id);
        } catch (error) {
            console.error('Error deleting book:', error);
        }
    }
};

async function borrowBook(book) {
    if (borrowedBooks.value.length >= 3) {
        notification.value = "⚠️ You can borrow only 3 books.";
        setTimeout(() => (notification.value = ""), 3000); // hide after 3s
        return;
    }

    try {
        await api.post(`/borrow/${book.id}`, {}, {
            headers: { Authorization: `Bearer ${token}` }
        });
        borrowedBooks.value.push(book.id); // mark as borrowed → disable button
    } catch (error) {
        console.error('Error borrowing book:', error);
    }
}

onMounted(() => {
    fetchBooks();
});
</script>

<style scoped>
.notification {
    background: #fef3c7;
    color: #92400e;
    padding: 10px;
    margin-bottom: 15px;
    border-radius: 6px;
    font-weight: 500;
    text-align: center;
}

    .container {
        max-width: 800px;
        margin: 40px auto;
        padding: 24px;
        background: #bca7a7;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }

    .title {
        font-size: 2rem;
        font-weight: bold;
        margin-bottom: 24px;
        text-align: center;
    }

    .books-table {
        width: 100%;
        border-collapse: collapse;
        background: #605050;
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 1px 4px rgba(0, 0, 0, 0.05);
    }

    .books-table th,
    .books-table td {
        padding: 12px 16px;
        border-bottom: 1px solid #667084;
        text-align: left;
    }

    .books-table th {
        background: #515660;
        font-weight: 600;
    }

    .books-table tr:hover {
        background: #49525c;
    }

    .action-btn {
        padding: 6px 14px;
        margin-right: 8px;
        border: none;
        border-radius: 4px;
        font-size: 0.95rem;
        cursor: pointer;
        transition: background 0.2s;
    }

    .action-btn.edit {
        background: #2563eb;
        color: #fff;
    }

    .action-btn.edit:hover {
        background: #1d4ed8;
    }

    .action-btn.delete {
        background: #ef4444;
        color: #fff;
    }

    .action-btn.delete:hover {
        background: #dc2626;
    }
</style>
