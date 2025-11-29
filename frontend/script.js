async function analyzeTasks() {
    let text = document.getElementById("jsonInput").value;

    if (text.trim() === "") {
        alert("Please paste JSON first.");
        return;
    }

    let tasks;
    try {
        tasks = JSON.parse(text);
    } catch (e) {
        alert("Invalid JSON format");
        return;
    }

    let response = await fetch("http://127.0.0.1:8000/api/tasks/analyze/?strategy=smart", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(tasks)
    });

    let data = await response.json();

    let box = document.getElementById("results");
    box.innerHTML = "";

    data.tasks.forEach(t => {
        box.innerHTML += `
            <div>
                <b>${t.title}</b><br>
                Score: ${t.score}<br>
                <small>${t.explanation}</small>
            </div>
        `;
    });
}
