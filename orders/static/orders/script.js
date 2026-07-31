document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('order-form');
    if (!form) return;

    form.addEventListener('submit', function (e) {
        const inputs = form.querySelectorAll('input[type="text"], input[type="date"]');
        let hasEmpty = false;

        inputs.forEach(function (input) {
            if (!input.value.trim()) {
                hasEmpty = true;
                input.style.border = '1px solid #c0392b';
            } else {
                input.style.border = '1px solid #ccc';
            }
        });

        if (hasEmpty) {
            e.preventDefault();
            const errorSpan = document.getElementById('form-error');
            if (errorSpan) {
                errorSpan.textContent = 'Please fill in all fields before submitting.';
            }
        }
    });
});
