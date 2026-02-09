function saveStatus() {
    const data = {
        date: document.getElementById("date").value,
        title: document.getElementById("title").value,
        content: document.getElementById("content").value,
        format: document.getElementById("format").value
    };

    fetch('/save_status', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(() => {
        loadStatus();
        document.getElementById("content").value = "";
    });
}

function loadStatus() {
    fetch('/get_status')
    .then(res => res.json())
    .then(data => {
        let list = document.getElementById("statusList");
        list.innerHTML = "";
        data.forEach(item => {
            list.innerHTML += `
                <div class="status-item">
                    <strong>${item.date}</strong><br>
                    <b>${item.title}</b><br>
                    ${item.content}<br>
                    <i>${item.format_type}</i>
                </div>
            `;
        });
    });
}

window.onload = loadStatus;