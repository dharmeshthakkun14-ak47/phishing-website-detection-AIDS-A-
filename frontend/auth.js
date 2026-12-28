document.addEventListener("DOMContentLoaded", async function () {

    try {

        const response = await fetch("/api/user");
        const user = await response.json();

        const navbar = document.querySelector(".navbar");

        if (!navbar) return;

        const profile = document.createElement("div");
        profile.className = "profile-dropdown";

        profile.innerHTML = `
            <button class="profile-button" id="profileButton">
                <img src="${user.picture}" alt="Profile"
                     onerror="this.style.display='none'">
                <span>${user.name}</span>
                <span class="profile-arrow">⌄</span>
            </button>

            <div class="profile-menu" id="profileMenu">

                <div class="profile-info">
                    <strong>${user.name}</strong>
                    <small>${user.email}</small>
                </div>

                <a href="/dashboard">📊 Dashboard</a>
                <a href="/logout" class="logout-link">🚪 Logout</a>

            </div>
        `;

        navbar.appendChild(profile);

        const button = document.getElementById("profileButton");
        const menu = document.getElementById("profileMenu");

        button.addEventListener("click", function () {
            menu.classList.toggle("show");
        });

        document.addEventListener("click", function (event) {

            if (!profile.contains(event.target)) {
                menu.classList.remove("show");
            }

        });

    } catch (error) {

        console.error("Profile loading error:", error);

    }

});