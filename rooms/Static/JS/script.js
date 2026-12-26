document.addEventListener("DOMContentLoaded", function () {

    // Delete confirmation
    const deleteForms = document.querySelectorAll(".delete-form");

    deleteForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const confirmDelete = confirm(
                "Are you sure you want to delete this room?"
            );

            if (!confirmDelete) {
                event.preventDefault();
            }

        });

    });


    // Automatically close alerts after 4 seconds
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function (alert) {

        setTimeout(function () {

            const closeButton = alert.querySelector(".btn-close");

            if (closeButton) {
                closeButton.click();
            }

        }, 4000);

    });

});