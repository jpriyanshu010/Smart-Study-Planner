
const taskForm = document.getElementById("taskForm");
const taskList = document.getElementById("taskList");

// Display today's date
document.getElementById("today").textContent =
    new Date().toDateString();

// Store tasks loaded from MySQL
let tasks = [];



async function loadTasks() {
    try {
        const response = await fetch("/api/tasks");

        if (!response.ok) {
            throw new Error("Unable to load tasks");
        }

        tasks = await response.json();

        displayTasks();

    } catch (error) {
        console.error("Error loading tasks:", error);
        taskList.textContent = "Unable to load tasks. Please check Flask and MySQL.";
    }
}




function displayTasks() {
    taskList.innerHTML = "";

    if (tasks.length === 0) {
        taskList.textContent = "No study tasks added yet.";
    }

    tasks.forEach((task) => {

        const taskDiv = document.createElement("div");

        taskDiv.className = task.completed
            ? "task completed"
            : "task";

        const details = document.createElement("div");

        const title = document.createElement("h3");
        title.textContent = task.title;

        const info = document.createElement("p");
        info.textContent = `${task.subject} | ${task.due_date}`;

        details.appendChild(title);
        details.appendChild(info);

        const actions = document.createElement("div");

        // Complete button
        const completeButton = document.createElement("button");
        completeButton.textContent = task.completed ? "Undo" : "✓";

        completeButton.addEventListener("click", () => {
            completeTask(task.id);
        });

        // Delete button
        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";

        deleteButton.addEventListener("click", () => {
            deleteTask(task.id);
        });

        actions.appendChild(completeButton);
        actions.appendChild(deleteButton);

        taskDiv.appendChild(details);
        taskDiv.appendChild(actions);

        taskList.appendChild(taskDiv);
    });

    updateStats();
}



function updateStats() {

    document.getElementById("totalTasks").textContent =
        tasks.length;

    document.getElementById("completedTasks").textContent =
        tasks.filter(task => task.completed).length;

    document.getElementById("pendingTasks").textContent =
        tasks.filter(task => !task.completed).length;
}




taskForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const title = document.getElementById("taskTitle").value.trim();

    const subject = document.getElementById("taskSubject").value.trim();

    const due_date = document.getElementById("taskDate").value;

    if (!title || !subject || !due_date) {
        alert("Please fill all fields.");
        return;
    }

    try {

        const response = await fetch("/api/tasks", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                title: title,
                subject: subject,
                due_date: due_date
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to add task");
        }

        alert("Task added successfully!");

        taskForm.reset();

        // Reload tasks from MySQL
        await loadTasks();

    } catch (error) {
        console.error("Error adding task:", error);
        alert(error.message);
    }
});




async function completeTask(taskId) {

    const task = tasks.find(t => t.id === taskId);

    if (!task) return;

    try {

        const response = await fetch(`/api/tasks/${taskId}`, {
            method: "PATCH",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                completed: !task.completed
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to update task");
        }

        await loadTasks();

    } catch (error) {
        console.error("Error updating task:", error);
        alert(error.message);
    }
}




async function deleteTask(taskId) {

    const confirmDelete = confirm(
        "Are you sure you want to delete this task?"
    );

    if (!confirmDelete) return;

    try {

        const response = await fetch(`/api/tasks/${taskId}`, {
            method: "DELETE"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to delete task");
        }

        alert("Task deleted successfully!");

        await loadTasks();

    } catch (error) {
        console.error("Error deleting task:", error);
        alert(error.message);
    }
}




loadTasks();
