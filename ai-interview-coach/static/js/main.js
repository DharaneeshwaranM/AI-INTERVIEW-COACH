// ---------- Theme toggle (dark/light) ----------
function initTheme() {
    const saved = localStorage.getItem("theme") || "dark";
    if (saved === "light") document.body.classList.add("light-mode");
    updateThemeIcon();
}

function toggleTheme() {
    document.body.classList.toggle("light-mode");
    const mode = document.body.classList.contains("light-mode") ? "light" : "dark";
    localStorage.setItem("theme", mode);
    updateThemeIcon();
}

function updateThemeIcon() {
    const icon = document.getElementById("themeIcon");
    if (!icon) return;
    icon.textContent = document.body.classList.contains("light-mode") ? "🌙" : "☀️";
}

// ---------- Sidebar toggle (mobile) ----------
function toggleSidebar() {
    const sidebar = document.querySelector(".sidebar");
    if (sidebar) sidebar.classList.toggle("open");
}

// ---------- Auto-dismiss alerts ----------
document.addEventListener("DOMContentLoaded", function () {
    initTheme();
    setTimeout(() => {
        document.querySelectorAll(".alert").forEach((el) => {
            el.style.transition = "opacity 0.5s ease";
            el.style.opacity = "0";
            setTimeout(() => el.remove(), 500);
        });
    }, 4000);
});

// ---------- Interview question timer ----------
function startQuestionTimer(totalSeconds, onExpire) {
    let remaining = totalSeconds;
    const display = document.getElementById("timerDisplay");
    const badge = document.getElementById("timerBadge");
    const hiddenInput = document.getElementById("timeTakenInput");
    const startedAt = Date.now();

    const interval = setInterval(() => {
        remaining -= 1;
        const mins = Math.floor(Math.max(remaining, 0) / 60);
        const secs = Math.max(remaining, 0) % 60;
        if (display) display.textContent = `${mins}:${secs.toString().padStart(2, "0")}`;

        if (remaining <= 20 && badge) badge.classList.add("timer-warning");

        if (hiddenInput) {
            hiddenInput.value = Math.floor((Date.now() - startedAt) / 1000);
        }

        if (remaining <= 0) {
            clearInterval(interval);
            if (typeof onExpire === "function") onExpire();
        }
    }, 1000);

    return interval;
}

function updateWordCount(textareaId, counterId) {
    const textarea = document.getElementById(textareaId);
    const counter = document.getElementById(counterId);
    if (!textarea || !counter) return;
    const update = () => {
        const words = textarea.value.trim().split(/\s+/).filter(Boolean).length;
        counter.textContent = `${words} word${words === 1 ? "" : "s"}`;
    };
    textarea.addEventListener("input", update);
    update();
}
