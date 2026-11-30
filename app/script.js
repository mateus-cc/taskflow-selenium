const form = document.getElementById("task-form");
const taskInput = document.getElementById("task-input");
const prioritySelect = document.getElementById("priority-select");
const errorEl = document.getElementById("error-message");
const toastEl = document.getElementById("toast-message");
const taskListEl = document.getElementById("task-list");
const counterEl = document.getElementById("task-counter");

const filterButtons = {
  all: document.getElementById("filter-all"),
  pending: document.getElementById("filter-pending"),
  done: document.getElementById("filter-done"),
};

let tasks = [];
let currentFilter = "all";
let nextId = 1;
let toastShowTimer = null;
let toastHideTimer = null;

function showError(message) {
  errorEl.textContent = message;
  errorEl.classList.remove("hidden");
}

function clearError() {
  errorEl.textContent = "";
  errorEl.classList.add("hidden");
}

// Atraso proposital de 350ms simulando resposta assíncrona para demonstrar Explicit Waits no Selenium
function showToast(message) {
  clearTimeout(toastShowTimer);
  clearTimeout(toastHideTimer);
  toastEl.classList.add("hidden");

  toastShowTimer = setTimeout(() => {
    toastEl.textContent = message;
    toastEl.classList.remove("hidden");

    toastHideTimer = setTimeout(() => {
      toastEl.classList.add("hidden");
    }, 3000);
  }, 350);
}

function updateCounter() {
  const pending = tasks.filter((t) => !t.done).length;
  const done = tasks.filter((t) => t.done).length;
  counterEl.textContent = `${pending} pendente(s) | ${done} concluída(s)`;
}

function renderTasks() {
  taskListEl.innerHTML = "";

  const filtered = tasks.filter((task) => {
    if (currentFilter === "pending") return !task.done;
    if (currentFilter === "done") return task.done;
    return true;
  });

  const priorityLabels = { baixa: "Baixa", media: "Média", alta: "Alta" };

  filtered.forEach((task) => {
    const li = document.createElement("li");
    li.className = `task-item${task.done ? " completed" : ""}`;
    li.dataset.id = task.id;

    li.innerHTML = `
      <div class="task-info">
        <span class="badge badge-${task.priority}">${priorityLabels[task.priority]}</span>
        <span class="task-title">${task.title}</span>
      </div>
      <div class="task-actions">
        <button type="button" class="btn-complete">${task.done ? "Reabrir" : "Concluir"}</button>
        <button type="button" class="btn-delete">Excluir</button>
      </div>
    `;

    li.querySelector(".btn-complete").addEventListener("click", () => {
      task.done = !task.done;
      renderTasks();
      showToast(task.done ? "Tarefa concluída!" : "Tarefa reaberta!");
    });

    li.querySelector(".btn-delete").addEventListener("click", () => {
      tasks = tasks.filter((t) => t.id !== task.id);
      renderTasks();
      showToast("Tarefa removida!");
    });

    taskListEl.appendChild(li);
  });

  updateCounter();
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  clearError();

  const title = taskInput.value.trim();
  const priority = prioritySelect.value;

  if (!title) {
    showError("Informe uma descrição para a tarefa.");
    return;
  }

  const duplicated = tasks.some(
    (t) => t.title.toLowerCase() === title.toLowerCase()
  );
  if (duplicated) {
    showError("Esta tarefa já foi cadastrada.");
    return;
  }

  tasks.push({ id: nextId++, title, priority, done: false });
  taskInput.value = "";
  renderTasks();
  showToast("Tarefa adicionada com sucesso!");
});

Object.entries(filterButtons).forEach(([filterKey, button]) => {
  button.addEventListener("click", () => {
    currentFilter = filterKey;
    Object.values(filterButtons).forEach((btn) => btn.classList.remove("active"));
    button.classList.add("active");
    renderTasks();
  });
});

renderTasks();