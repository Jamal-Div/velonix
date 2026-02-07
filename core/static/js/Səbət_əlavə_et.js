// Səbətə əlavə etmək funksiyası
function addToCart(name, price) {
    let cart = JSON.parse(localStorage.getItem('cart')) || [];

    // Əgər məhsul artıq varsa, miqdarı artır
    let existing = cart.find(item => item.name === name);
    if(existing) {
        existing.quantity += 1;
    } else {
        cart.push({name: name, price: price, quantity: 1});
    }

    localStorage.setItem('cart', JSON.stringify(cart));
    window.location.href = "http://127.0.0.1:8000/sebet/"; }