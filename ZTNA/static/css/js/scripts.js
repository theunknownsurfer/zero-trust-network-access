console.log("ZTNA Simulation: JavaScript Loaded");

document.addEventListener("DOMContentLoaded", () => {
    const loginForm = document.querySelector("form");
    if (loginForm) {
        loginForm.addEventListener("submit", () => {
            alert("Submitting form for ZTNA access validation...");
        });
    }
});