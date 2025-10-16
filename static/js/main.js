// Event form submission
const eventForm = document.getElementById('eventForm');
if(eventForm){
    eventForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const name = eventForm.event_name.value.trim();
        const date = eventForm.event_date.value;

        if(name && date){
            // Send POST request to backend
            const res = await fetch('/add_event', {
                method: 'POST',
                headers: {'Content-Type':'application/json'},
                body: JSON.stringify({event_name: name, event_date: date})
            });
            const data = await res.json();
            if(data.success){
                eventForm.reset();
                loadEvents();  // refresh table
            } else {
                alert(data.message);
            }
        }
    });
}

// Function to load events and populate table
async function loadEvents(){
    const res = await fetch('/get_events');
    const events = await res.json();
    const tableBody = document.querySelector('#eventsTable tbody');
    tableBody.innerHTML = '';
    events.forEach(ev => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${ev.event_name}</td>
            <td>${ev.event_date}</td>
            <td><button class="delete-btn" onclick="deleteEvent(${ev.id})">Delete</button></td>
        `;
        tableBody.appendChild(tr);
    });
}

// Function to delete event
async function deleteEvent(id){
    if(confirm('Are you sure you want to delete this event?')){
        const res = await fetch(`/delete_event/${id}`, {method: 'POST'});
        const data = await res.json();
        if(data.success){
            loadEvents();
        }
    }
}

// Load events on page load
if(document.querySelector('#eventsTable')){
    loadEvents();
}
