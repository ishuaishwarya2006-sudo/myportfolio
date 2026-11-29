
// Portfolio welcome message
console.log("Welcome to Renuka Aishwarya's Portfolio!");

// Smooth navigation
document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', function () {
        console.log("Navigating to: " + this.textContent);
    });
});

// Contact form validation
const contactForm = document.querySelector('.contact-form');

if (contactForm) {
    contactForm.addEventListener('submit', function () {
        console.log("Contact form submitted!");
    });
}
