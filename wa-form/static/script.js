const form = document.getElementById("waForm");
const button = document.getElementById("submitButton");
const loading = document.getElementById("loading");
const message = document.getElementById("message");

form.addEventListener("submit", async (e) => {

    e.preventDefault();

    message.className = "message hidden";
    message.textContent = "";

    loading.classList.remove("hidden");

    button.disabled = true;
    button.textContent = "Mengirim...";

    const nomor = document.getElementById("nomor").value.trim();

    if (nomor === "") {

        loading.classList.add("hidden");

        button.disabled = false;
        button.textContent = "Kirim Nomor";

        message.className = "message error";
        message.textContent = "Nomor WhatsApp wajib diisi.";

        return;

    }

    try {

        const formData = new FormData();

        formData.append("nomor", nomor);

        const response = await fetch("/submit", {

            method: "POST",

            body: formData

        });

        const result = await response.json();

        loading.classList.add("hidden");

        button.disabled = false;
        button.textContent = "Kirim Nomor";

        if (response.ok && result.success) {

            message.className = "message success";
            message.textContent = result.message;

            form.reset();

        } else {

            message.className = "message error";
            message.textContent = result.message || "Terjadi kesalahan.";

        }

    } catch (error) {

        console.error(error);

        loading.classList.add("hidden");

        button.disabled = false;
        button.textContent = "Kirim Nomor";

        message.className = "message error";
        message.textContent = "Tidak dapat terhubung ke server.";

    }

});