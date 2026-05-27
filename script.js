async function loadUsers() {

    const response = await fetch('/get_users');

    const users = await response.json();

    const usersDiv = document.getElementById('users');

    usersDiv.innerHTML = '';

    users.forEach(user => {

        usersDiv.innerHTML += `

            <div class="user-card">

                <div>

                    <h3>${user.name}</h3>

                    <p class="${
                        user.available
                        ? 'available'
                        : 'not-available'
                    }">

                        ${
                            user.available
                            ? 'Available'
                            : 'Not Available'
                        }

                    </p>

                </div>

                <button onclick="toggleUser(${user.id})">

                    Toggle

                </button>

            </div>
        `;
    });
}


async function toggleUser(userId) {

    await fetch(`/toggle/${userId}`, {

        method: 'POST'
    });

    loadUsers();
}


loadUsers();