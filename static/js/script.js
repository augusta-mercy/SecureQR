// ================= Counter Animation =================

const counters = document.querySelectorAll(".counter");

counters.forEach(counter => {

    const updateCounter = () => {

        const target = +counter.getAttribute("data-target");
        const count = +counter.innerText;

        const increment = Math.ceil(target / 80);

        if (count < target) {

            counter.innerText = count + increment;

            setTimeout(updateCounter, 30);

        } else {

            counter.innerText = target;

        }

    };

    updateCounter();

});

// ================= Mouse Glow =================

const glow = document.createElement("div");
glow.className = "cursor-glow";
document.body.appendChild(glow);

document.addEventListener("mousemove", (e) => {

    glow.style.left = e.clientX + "px";
    glow.style.top = e.clientY + "px";

});

// ================= Loading Screen =================

window.addEventListener("load", () => {

    const loader = document.createElement("div");

    loader.className = "loader";

    loader.innerHTML = "<h1>SecureQR</h1>";

    document.body.appendChild(loader);

    setTimeout(() => {

        loader.style.opacity = "0";

        loader.style.transition = ".8s";

        setTimeout(() => {

            loader.remove();

        }, 800);

    }, 1200);

});

// ================= Scroll Progress =================

const progress = document.createElement("div");

progress.className = "progress-bar-scroll";

document.body.appendChild(progress);

window.addEventListener("scroll", () => {

    const total = document.documentElement.scrollHeight - window.innerHeight;

    const width = (window.pageYOffset / total) * 100;

    progress.style.width = width + "%";

});

// ================= Reveal Animation =================

const reveals = document.querySelectorAll(".reveal");

function revealOnScroll() {

    reveals.forEach((element) => {

        if (element.getBoundingClientRect().top < window.innerHeight - 120) {

            element.classList.add("active");

        }

    });

}

window.addEventListener("scroll", revealOnScroll);

revealOnScroll();

// ================= Theme Toggle =================

const themeBtn = document.getElementById("themeToggle");

if (themeBtn) {

    themeBtn.addEventListener("click", () => {

        document.body.classList.toggle("light-mode");

        const icon = themeBtn.querySelector("i");

        if (document.body.classList.contains("light-mode")) {

            icon.className = "fa-solid fa-sun";

        } else {

            icon.className = "fa-solid fa-moon";

        }

    });

}

// ================= Particles =================

if (typeof particlesJS !== "undefined") {

    particlesJS("particles-js", {

        particles: {

            number: { value: 60 },

            color: { value: "#22d3ee" },

            shape: { type: "circle" },

            opacity: { value: 0.3 },

            size: { value: 3 },

            line_linked: {

                enable: true,

                distance: 150,

                color: "#22d3ee",

                opacity: 0.2

            },

            move: {

                enable: true,

                speed: 2

            }

        }

    });

}

// ================= QR Preview =================

const qrInput = document.getElementById("qrImage");

if (qrInput) {

    qrInput.addEventListener("change", function () {

        const file = this.files[0];

        if (!file) return;

        const reader = new FileReader();

        reader.onload = function (e) {

            const preview = document.getElementById("previewImage");

            if (preview) {

                preview.src = e.target.result;

                preview.style.display = "block";

            }

            const scanner = document.getElementById("scannerFrame");

            if (scanner) {

                scanner.style.display = "block";

            }

        };

        reader.readAsDataURL(file);

    });

}

// ================= Toast =================

function showToast(message, type = "success") {

    const toast = document.getElementById("liveToast");

    const text = document.getElementById("toastMessage");

    if (!toast || !text || typeof bootstrap === "undefined") return;

    text.innerHTML = message;

    toast.classList.remove(

        "text-bg-success",

        "text-bg-danger",

        "text-bg-warning"

    );

    if (type === "success")
        toast.classList.add("text-bg-success");

    if (type === "danger")
        toast.classList.add("text-bg-danger");

    if (type === "warning")
        toast.classList.add("text-bg-warning");

    new bootstrap.Toast(toast).show();

}

// ================= Button Loading =================

document.addEventListener("DOMContentLoaded", () => {

    document.querySelectorAll("form").forEach(form => {

        form.addEventListener("submit", () => {

            const btn = form.querySelector("button[type='submit']");

            if (btn) {

                btn.disabled = true;

                btn.innerHTML = `
                <span class="spinner-border spinner-border-sm me-2"></span>
                Processing...
                `;

            }

        });

    });

});

// ================= Drag & Drop =================

const dropArea = document.getElementById("dropArea");

const fileInput = document.getElementById("qrImage");

if (dropArea && fileInput) {

    dropArea.addEventListener("click", () => fileInput.click());

    dropArea.addEventListener("dragover", (e) => {

        e.preventDefault();

        dropArea.classList.add("dragover");

    });

    dropArea.addEventListener("dragleave", () => {

        dropArea.classList.remove("dragover");

    });

    dropArea.addEventListener("drop", (e) => {

        e.preventDefault();

        dropArea.classList.remove("dragover");

        fileInput.files = e.dataTransfer.files;

        fileInput.dispatchEvent(new Event("change"));

    });

}


/* ================= Floating Sparkles ================= */

for(let i=0;i<40;i++){

const sparkle=document.createElement("div");

sparkle.className="sparkle";

sparkle.style.left=Math.random()*100+"vw";

sparkle.style.animationDuration=
5+Math.random()*8+"s";

sparkle.style.animationDelay=
Math.random()*5+"s";

document.body.appendChild(sparkle);

}

