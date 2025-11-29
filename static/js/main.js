// Smooth scroll for navbar links
document.querySelectorAll(".nav-link").forEach(link => {
    link.addEventListener("click", (e) => {
        e.preventDefault();
        const targetId = link.getAttribute("href");
        const target = document.querySelector(targetId);
        if (target) {
            target.scrollIntoView({ behavior: "smooth" });
        }
    });
});

// Search button -> scroll to form + focus area
const searchBtn = document.getElementById("search-btn");
const areaInput = document.getElementById("area");

if (searchBtn && areaInput) {
    searchBtn.addEventListener("click", () => {
        const form = document.getElementById("price-form");
        if (form) {
            form.scrollIntoView({ behavior: "smooth", block: "center" });
            setTimeout(() => areaInput.focus(), 400);
        }
    });
}

// Sign in button -> simple popup (demo)
const signinBtn = document.getElementById("signin-btn");
if (signinBtn) {
    signinBtn.addEventListener("click", () => {
        alert("Sign-in page coming soon! Abhi sirf demo hai 😄");
    });
}

// FAQ accordion
document.querySelectorAll(".faq-item").forEach(item => {
    const q = item.querySelector(".faq-question");
    if (!q) return;
    q.addEventListener("click", () => {
        item.classList.toggle("open");
    });
});

// Result box animation
const resultBox = document.getElementById("result-box");
if (resultBox) {
    resultBox.classList.add("show");
    resultBox.scrollIntoView({ behavior: "smooth", block: "center" });
}

/* ===============================
   PROFILE DROPDOWN (NEW - ADDED)
================================*/

document.addEventListener("DOMContentLoaded", function () {
    const profileToggle = document.getElementById("profile-toggle");
    const profileMenu = document.getElementById("profile-menu");

    if (profileToggle && profileMenu) {
        // Click to open/close dropdown
        profileToggle.addEventListener("click", function () {
            profileMenu.classList.toggle("show");
        });

        // Outside click -> close dropdown
        document.addEventListener("click", function (e) {
            if (!profileToggle.contains(e.target) && !profileMenu.contains(e.target)) {
                profileMenu.classList.remove("show");
            }
        });
    }
});
