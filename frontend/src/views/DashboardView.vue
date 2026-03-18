<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const applications = ref([])
const showForm = ref(false)
const formMode = ref('add') // 'add' or 'edit'
const errorMsg = ref('')

const currentApp = ref({
  id: null,
  company: '',
  role: '',
  status: 'Applied',
  notes: ''
})

const fetchApplications = async () => {
  try {
    const res = await api.get('/applications')
    applications.value = res.data
  } catch (err) {
    if (err.response?.status === 401) {
      // Token expired or invalid, let router handle it via logout or just redirect
      window.location.href = '/login'
    }
  }
}

const openAddForm = () => {
  formMode.value = 'add'
  currentApp.value = { id: null, company: '', role: '', status: 'Applied', notes: '' }
  showForm.value = true
}

const openEditForm = (app) => {
  formMode.value = 'edit'
  currentApp.value = { ...app }
  showForm.value = true
}

const submitForm = async () => {
  try {
    if (formMode.value === 'add') {
      await api.post('/applications', currentApp.value)
    } else {
      await api.put(`/applications/${currentApp.value.id}`, currentApp.value)
    }
    showForm.value = false
    await fetchApplications()
  } catch (err) {
    errorMsg.value = err.response?.data?.message || 'Action failed'
  }
}

const deleteApp = async (id) => {
  if (!confirm('Are you sure you want to delete this application?')) return
  try {
    await api.delete(`/applications/${id}`)
    await fetchApplications()
  } catch (err) {
    alert(err.response?.data?.message || 'Delete failed')
  }
}

onMounted(() => {
  fetchApplications()
})
</script>

<template>
  <div class="dashboard">
    <div class="dashboard-header">
      <h2>My Job Applications</h2>
      <button class="btn" @click="openAddForm">+ New Application</button>
    </div>

    <div v-if="applications.length === 0" class="empty-state">
      <p>No job applications tracked yet. Click "New Application" to start!</p>
    </div>

    <div v-else class="grid">
      <div v-for="app in applications" :key="app.id" class="card">
        <h3>{{ app.company }}</h3>
        <p class="role">{{ app.role }}</p>
        <span :class="['status-badge', 'status-' + app.status.toLowerCase()]">
          {{ app.status }}
        </span>
        <p class="date">Applied: {{ new Date(app.date).toLocaleDateString() }}</p>
        <p class="notes" v-if="app.notes">{{ app.notes }}</p>
        
        <div class="card-actions">
          <button class="btn-text" @click="openEditForm(app)">Edit</button>
          <button class="btn-text text-danger" @click="deleteApp(app.id)">Delete</button>
        </div>
      </div>
    </div>

    <!-- Modal Form -->
    <div v-if="showForm" class="modal-backdrop">
      <div class="modal">
        <h3>{{ formMode === 'add' ? 'Add Application' : 'Edit Application' }}</h3>
        <form @submit.prevent="submitForm">
          <div v-if="errorMsg" class="error">{{ errorMsg }}</div>
          
          <div class="form-group">
            <label>Company</label>
            <input type="text" v-model="currentApp.company" required />
          </div>
          <div class="form-group">
            <label>Role</label>
            <input type="text" v-model="currentApp.role" required />
          </div>
          <div class="form-group">
            <label>Status</label>
            <select v-model="currentApp.status">
              <option value="Applied">Applied</option>
              <option value="Interviewing">Interviewing</option>
              <option value="Offered">Offered</option>
              <option value="Rejected">Rejected</option>
            </select>
          </div>
          <div class="form-group">
            <label>Notes</label>
            <textarea v-model="currentApp.notes" rows="4"></textarea>
          </div>
          
          <div class="modal-actions">
            <button type="button" class="btn-text" @click="showForm = false">Cancel</button>
            <button type="submit" class="btn">Save</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dashboard-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.empty-state {
  text-align: center;
  padding: 4rem 2rem;
  background: var(--surface);
  border-radius: 8px;
  color: #6b7280;
}

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
}

.card {
  background: var(--surface);
  border-radius: 8px;
  padding: 1.5rem;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  display: flex;
  flex-direction: column;
}

.card h3 {
  margin: 0;
  font-size: 1.25rem;
  color: var(--text);
}

.role {
  color: #4b5563;
  margin: 0.5rem 0;
  font-weight: 500;
}

.date {
  font-size: 0.875rem;
  color: #9ca3af;
  margin-top: 0.5rem;
}

.notes {
  font-size: 0.875rem;
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid var(--border);
  flex-grow: 1;
}

.status-badge {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 600;
  width: fit-content;
  margin-top: 0.5rem;
}

.status-applied { background: #e0e7ff; color: #3730a3; }
.status-interviewing { background: #fef08a; color: #854d0e; }
.status-offered { background: #dcfce3; color: #166534; }
.status-rejected { background: #fee2e2; color: #991b1b; }

.card-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  margin-top: 1rem;
}

.btn-text {
  background: none;
  border: none;
  color: var(--primary);
  cursor: pointer;
  font-weight: 500;
}

.btn-text:hover {
  text-decoration: underline;
}

.text-danger {
  color: #dc2626;
}

/* Modal Styles */
.modal-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 50;
}

.modal {
  background: var(--surface);
  padding: 2rem;
  border-radius: 8px;
  width: 100%;
  max-width: 500px;
}

form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-top: 1rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

input, select, textarea {
  padding: 0.5rem;
  border: 1px solid var(--border);
  border-radius: 4px;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  margin-top: 1rem;
}
</style>
