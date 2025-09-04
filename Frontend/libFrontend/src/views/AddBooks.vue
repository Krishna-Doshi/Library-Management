<template>
    <div class="form-container">
        <div class="field-row">
            <label class="field-label" for="book-title">Title:</label>
            <FormKit
                id="book-title"
                type="text"
                v-model="book.title"
                placeholder="Enter book title"
                validate="required"
                input-class="input-field"
            />
        </div>
        <div class="field-row">
            <label class="field-label" for="book-author">Author:</label>
            <FormKit
                id="book-author"
                type="text"
                v-model="book.author"
                placeholder="Enter author name"
                validate="required"
                input-class="input-field"
            />
        </div>
        <Button @click="addBooks()" class="submit-btn" v-if="!isEditing">Add Book</Button>
        <Button @click="editBook()" class="submit-btn" v-if="isEditing">Edit Book</Button>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from '@/api/axios';
import Button from 'primevue/button';
import { useRoute, useRouter } from 'vue-router';
import Swal from 'sweetalert2';

const route = useRoute();
const router = useRouter();

const book = ref({
    title: "",
    author: ""
})

function addBooks(){
    axios.post("/books/", book.value, {
        headers: { "Content-Type": "application/json",
                   "Authorization": `Bearer ${localStorage.getItem("token")}` }
    })
    .then(() => {
        Swal.fire({
            icon: 'success',
            title: 'Book added successfully!',
            timer: 1500,
            showConfirmButton: false
        });
        router.push({ name: 'books' });
    })
    .catch(error => {
        if (error.response && error.response.status === 403) {
            Swal.fire({
                icon: 'error',
                title: 'Access Denied',
                text: 'You are not authorized to perform this action.',
            });
        } else {
            Swal.fire({
                icon: 'error',
                title: 'Error',
                text: 'Something went wrong while adding the book.',
            });
        }
    });
}
const isEditing = ref(false);

async function editBook() {
  try {
    const response = await axios.put(`/books/${book.value.id}`, book.value, {
      headers: { "Content-Type": "application/json" }
    });

    Swal.fire({
      icon: 'success',
      title: 'Book updated successfully!',
      showConfirmButton: true,
      timer: 1500
    });

    router.push({ name: 'books' });

  } catch (error) {
    if (error.response && error.response.status === 403) {
      Swal.fire({
        icon: 'error',
        title: 'Access Denied',
        text: 'You do not have permission to edit this book.',
      });
    } else {
      Swal.fire({
        icon: 'error',
        title: 'Error',
        text: error.response?.data?.message || 'Something went wrong!',
      });
    }
  }
}


function fetchBook(id) {
    axios.get(`/books/${id}`)
        .then(response => {
            book.value = response.data;
        })
        .catch(error => {
            console.error('Error fetching book:', error);
        });
}


onMounted(()=>{
    if (route.query.id) {
        isEditing.value = true;
        fetchBook(route.query.id);
    }
});
</script>

<style scoped>
.form-container {
    max-width: 500px;
    margin: 60px auto;
    padding: 48px 32px;
    background: #fff;
    border-radius: 32px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.12);
    display: flex;
    flex-direction: column;
    align-items: center;
    font-size: 1.35rem;
}

.field-row {
    display: flex;
    align-items: center;
    width: 100%;
    margin-bottom: 28px;
}

.field-label {
    min-width: 80px;
    margin-right: 16px;
    font-weight: 500;
    font-size: 1.1rem;
    color: #374151;
}

.input-field {
    flex: 1;
    padding: 16px 20px;
    border: 1px solid #d1d5db;
    border-radius: 20px;
    font-size: 1.15rem;
    background: #f9fafb;
    transition: border-color 0.2s;
}

.input-field:focus {
    border-color: #2563eb;
    outline: none;
    background: #fff;
}

.submit-btn {
    width: 25%;
    margin-top: 12px;
    border-radius: 20px;
    font-size: 1.2rem;
    padding: 16px 0;
    background: #2563eb !important;
    color: #fff !important;
    border: none;
    box-shadow: 0 2px 8px rgba(37,99,235,0.12);
    transition: background 0.2s;
}

.submit-btn:hover {
    background: #1d4ed8 !important;
}
</style>