function showSection(sectionName) {
    document.querySelectorAll("main section").forEach(section => {
        section.hidden = true;
    });

    document.getElementById(sectionName).hidden = false;
}

function addProduct() {
    const name = document.getElementById("productName").value.trim();
    const price = document.getElementById("productPrice").value.trim();
    const list = document.getElementById("productList");

    if (name === "" || price === "") {
        alert("Моля, попълни име и цена!");
        return;
    }

    const product = document.createElement("p");
    product.textContent = name + " — " + price + " лв.";

    list.appendChild(product);

    document.getElementById("productName").value = "";
    document.getElementById("productPrice").value = "";
}

showSection("orders");
