function loadCart() {
        let cart = JSON.parse(localStorage.getItem('cart')) || [];
        let cartContainer = document.getElementById('cart-items');
        let total = 0;
        cartContainer.innerHTML = "";

        if(cart.length === 0){
            cartContainer.innerHTML = "<p>Səbətiniz boşdur.</p>";
        } else {
            cart.forEach((item, index) => {
                total += item.price * item.quantity;
                let div = document.createElement('div');
                div.className = "mb-3 p-3 border rounded d-flex justify-content-between align-items-center";
                div.innerHTML = `
                    <div>
                        <strong>${item.name}</strong><br>
                        $${item.price.toFixed(2)} x 
                        <button class="btn btn-sm btn-outline-secondary" onclick="updateQuantity(${index}, -1)">-</button>
                        ${item.quantity}
                        <button class="btn btn-sm btn-outline-secondary" onclick="updateQuantity(${index}, 1)">+</button>
                    </div>
                    <button class="btn btn-sm btn-danger" onclick="removeItem(${index})">Sil</button>
                `;
                cartContainer.appendChild(div);
            });
        }

        document.getElementById('total-price').innerText = "Ümumi məbləğ: $" + total.toFixed(2);
    }

    function updateQuantity(index, change) {
        let cart = JSON.parse(localStorage.getItem('cart')) || [];
        cart[index].quantity += change;
        if(cart[index].quantity <= 0) cart.splice(index, 1);
        localStorage.setItem('cart', JSON.stringify(cart));
        loadCart();
    }

    function removeItem(index) {
        let cart = JSON.parse(localStorage.getItem('cart')) || [];
        cart.splice(index, 1);
        localStorage.setItem('cart', JSON.stringify(cart));
        loadCart();
    }

    function clearCart() {
        localStorage.removeItem('cart');
        loadCart();
    }

    window.onload = loadCart;