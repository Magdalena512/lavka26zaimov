
const orderForm = document.getElementById("orderForm");
const totalPrice = document.getElementById("totalPrice");
const message = document.getElementById("gotovo");

const products = document.querySelectorAll(
    'input[name="product"]'
);

// Изчисляване на общата цена
function calculateTotal() {
    let total = 0;

    products.forEach(product => {
        if (product.checked) {
            total += Number(product.dataset.price);
        }
    });

    totalPrice.textContent =
        `Обща сума: ${total.toFixed(2)} €`;

    return total;
}

// Следим избраните продукти
products.forEach(product => {
    product.addEventListener("change", calculateTotal);
});

// Обработка на поръчката
orderForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const studentName = document
        .getElementById("studentName")
        .value.trim();

    const breakTime = document
        .getElementById("breakTime")
        .value;

    const selectedProducts = [];

    products.forEach(product => {
        if (product.checked) {
            selectedProducts.push(product.value);
        }
    });

    if (studentName === "" || breakTime === "") {
        alert("Моля, попълни всички полета!");
        return;
    }

    if (selectedProducts.length === 0) {
        alert("Моля, избери поне един продукт!");
        return;
    }

    const total = calculateTotal();

    message.innerHTML = `
        🎀 <strong>Поръчката е приета!</strong><br><br>
        Ученик: ${studentName}<br>
        Междучасие: ${breakTime}<br>
        Продукти: ${selectedProducts.join(", ")}<br>
        Обща сума: ${total.toFixed(2)} €<br><br>
        ✨ Ще те чака готова на лавката!
    `;

    message.classList.add("success");
});
