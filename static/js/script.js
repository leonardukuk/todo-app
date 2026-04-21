document.addEventListener('DOMContentLoaded', fetchTasks);
const form = document.getElementById('task-form');

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const task = {
        title: document.getElementById('title').value,
        category: document.getElementById('category').value,
        priority: document.getElementById('priority').value,
        due_date: document.getElementById('due_date').value
    };
    await fetch('/api/tasks', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(task) });
    fetchTasks();
    form.reset();
});

async function fetchTasks() {
    const res = await fetch('/api/tasks');
    const tasks = await res.json();
    renderTasks(tasks);
}

function renderTasks(tasks) {
    const list = document.getElementById('task-list');
    list.innerHTML = '';
    tasks.forEach(t => {
        const div = document.createElement('div');
        div.className = `task-card ${t.status}`;
        div.innerHTML = `<div><h3>${t.title}</h3><p>${t.category} | ${t.priority}</p></div>
                         <button onclick="toggleTask(${t.id})">${t.status === 'completed' ? 'Undo' : 'Done'}</button>
                         <button onclick="deleteTask(${t.id})" style="background:var(--red)">Delete</button>`;
        list.appendChild(div);
    });
    updateProgress(tasks);
}

async function toggleTask(id) { await fetch(`/api/tasks/${id}`, { method: 'PUT' }); fetchTasks(); }
async function deleteTask(id) { await fetch(`/api/tasks/${id}`, { method: 'DELETE' }); fetchTasks(); }

function updateProgress(tasks) {
    const completed = tasks.filter(t => t.status === 'completed').length;
    const percent = tasks.length > 0 ? (completed / tasks.length) * 100 : 0;
    document.getElementById('progress-fill').style.width = `${percent}%`;
}