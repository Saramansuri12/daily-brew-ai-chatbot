
// Get HTML elements
const productSelect = document.getElementById("product-select");

// Load and display product details
async function loadProduct(productId) {
    try {
        const response = await fetch(`products/${productId}.json`);

        if (!response.ok) {
            throw new Error("Product data could not be loaded.");
        }

        const product = await response.json();

        // Product information
        document.getElementById("product-name").textContent = product.name;
        document.getElementById("product-subtitle").textContent = product.subtitle;
        document.getElementById("product-pack").textContent = product.pack;

        document.getElementById("product-image").src = product.image;
        document.getElementById("product-image").alt = product.name;

        document.getElementById("product-price").textContent = `₹${product.price}`;
        document.getElementById("product-mrp").textContent = `₹${product.mrp}`;

        const discount = Math.round(
            ((product.mrp - product.price) / product.mrp) * 100
        );

        document.getElementById("product-discount").textContent =
            `You save ₹${product.mrp - product.price} (${discount}% OFF)`;

        // Display benefits
        const benefitsContainer = document.getElementById("benefits");
        benefitsContainer.innerHTML = "";

        product.benefits.forEach(benefit => {
            benefitsContainer.innerHTML += `
                <div class="benefit-card">
                    <h3>${benefit.title}</h3>
                    <p>${benefit.description}</p>
                </div>
            `;
        });

        // Display ingredients
        const ingredientsContainer = document.getElementById("ingredients");
        ingredientsContainer.innerHTML = "";

        product.ingredients.forEach(ingredient => {
            ingredientsContainer.innerHTML += `<li>${ingredient}</li>`;
        });

        // Display serving instructions
        const servingContainer = document.getElementById("serving");
        servingContainer.innerHTML = "";

        product.serving.forEach(step => {
            servingContainer.innerHTML += `<li>${step}</li>`;
        });

        // Display FAQs
        const faqsContainer = document.getElementById("faqs");
        faqsContainer.innerHTML = "";

        product.faqs.forEach(faq => {
            faqsContainer.innerHTML += `
                <div class="faq-item">
                    <h3>${faq.question}</h3>
                    <p>${faq.answer}</p>
                </div>
            `;
        });

        // Display reviews
        document.getElementById("review-rating").textContent =
            `⭐ ${product.reviews.rating}/5`;

        document.getElementById("review-total").textContent =
            `(${product.reviews.total} reviews)`;

        const reviewsContainer = document.getElementById("reviews");
        reviewsContainer.innerHTML = "";

        product.reviews.items.forEach(review => {
            reviewsContainer.innerHTML += `
                <div class="review-card">
                    <h3>${review.name} - ⭐ ${review.rating}/5</h3>
                    <p>${review.comment}</p>
                </div>
            `;
        });

    } catch (error) {
        console.error("Error:", error);
        document.getElementById("product-name").textContent =
            "Unable to load product. Please try again.";
    }
}

// Change product when dropdown selection changes
productSelect.addEventListener("change", function () {
    loadProduct(this.value);
});

// Load offer banner from configuration file
async function loadOffer() {
    try {
        const response = await fetch("offer-config.json");

        if (!response.ok) {
            throw new Error("Offer configuration could not be loaded.");
        }

        const offer = await response.json();

        const now = new Date();
        const startDate = new Date(offer.startDate);
        const endDate = new Date(offer.endDate);

        const isOfferActive =
            offer.enabled &&
            now >= startDate &&
            now <= endDate;

        const banner = document.getElementById("offer-banner");

        if (isOfferActive) {
            banner.style.display = "block";

            document.getElementById("offer-message").textContent =
                offer.message;

            document.getElementById("coupon-code").textContent =
                `Use code: ${offer.couponCode}`;
        } else {
            banner.style.display = "none";
        }

    } catch (error) {
        console.error("Offer error:", error);
        document.getElementById("offer-banner").style.display = "none";
    }
}

// Initial page loading
loadProduct("classic-cold-brew");
loadOffer();
// Add to Cart functionality
document.querySelector(".buy-button").addEventListener("click", function () {
    const productName = document.getElementById("product-name").textContent;

    alert(productName + " added to cart successfully!");
});