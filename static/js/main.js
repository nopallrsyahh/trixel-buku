// TRIXEL - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    initTooltips();
    
    // Initialize animations
    initAnimations();
    
    // Initialize cart functionality
    initCart();
    
    // Initialize search
    initSearch();
    
    // Initialize modals
    initModals();
    
    // Initialize form validations
    initFormValidations();
    
    // Initialize image previews
    initImagePreviews();
    
    // Initialize custom radio buttons
    initCustomRadios();
    
    // Initialize tabs
    initTabs();
});

// Tooltip Initialization
function initTooltips() {
    const tooltips = document.querySelectorAll('[data-tooltip]');
    tooltips.forEach(tooltip => {
        tooltip.addEventListener('mouseenter', showTooltip);
        tooltip.addEventListener('mouseleave', hideTooltip);
    });
}

function showTooltip(e) {
    const tooltip = e.target.querySelector('.tooltip-text') || e.target;
    tooltip.setAttribute('data-show', 'true');
}

function hideTooltip(e) {
    const tooltip = e.target.querySelector('.tooltip-text') || e.target;
    tooltip.removeAttribute('data-show');
}

// Animation on Scroll
function initAnimations() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-fade-in');
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.1
    });
    
    document.querySelectorAll('.card, .stat-card, .book-item').forEach(el => {
        observer.observe(el);
    });
}

// Cart Functionality
function initCart() {
    // Quantity controls
    document.querySelectorAll('.quantity-control').forEach(control => {
        const decreaseBtn = control.querySelector('.decrease');
        const increaseBtn = control.querySelector('.increase');
        const quantitySpan = control.querySelector('span');
        
        if (decreaseBtn) {
            decreaseBtn.addEventListener('click', () => {
                let qty = parseInt(quantitySpan.textContent);
                if (qty > 1) {
                    qty--;
                    quantitySpan.textContent = qty;
                    updateCartTotal();
                }
            });
        }
        
        if (increaseBtn) {
            increaseBtn.addEventListener('click', () => {
                let qty = parseInt(quantitySpan.textContent);
                qty++;
                quantitySpan.textContent = qty;
                updateCartTotal();
            });
        }
    });
}

function updateCartTotal() {
    let total = 0;
    document.querySelectorAll('.cart-item').forEach(item => {
        const price = parseFloat(item.dataset.price);
        const qty = parseInt(item.querySelector('.quantity-control span').textContent);
        const subtotal = price * qty;
        item.querySelector('.subtotal').textContent = formatRupiah(subtotal);
        total += subtotal;
    });
    
    const totalElement = document.querySelector('.cart-total');
    if (totalElement) {
        totalElement.textContent = formatRupiah(total);
    }
}

// Search Functionality
function initSearch() {
    const searchInput = document.querySelector('.search-box input');
    if (searchInput) {
        searchInput.addEventListener('input', debounce(function(e) {
            const query = e.target.value.toLowerCase();
            filterBooks(query);
        }, 300));
    }
}

function filterBooks(query) {
    const books = document.querySelectorAll('.book-item');
    books.forEach(book => {
        const title = book.querySelector('h3').textContent.toLowerCase();
        const author = book.querySelector('.author').textContent.toLowerCase();
        
        if (title.includes(query) || author.includes(query)) {
            book.style.display = 'block';
            book.classList.add('animate-fade-in');
        } else {
            book.style.display = 'none';
        }
    });
}

// Debounce function
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Modal Initialization
function initModals() {
    const modalTriggers = document.querySelectorAll('[data-modal]');
    modalTriggers.forEach(trigger => {
        trigger.addEventListener('click', () => {
            const modalId = trigger.dataset.modal;
            const modal = document.querySelector(modalId);
            if (modal) {
                modal.classList.add('active');
            }
        });
    });
    
    const modalCloses = document.querySelectorAll('.modal-close');
    modalCloses.forEach(close => {
        close.addEventListener('click', () => {
            const modal = close.closest('.modal');
            modal.classList.remove('active');
        });
    });
    
    // Close modal on outside click
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.classList.remove('active');
            }
        });
    });
}

// Form Validations
function initFormValidations() {
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', (e) => {
            const requiredFields = form.querySelectorAll('[required]');
            let isValid = true;
            
            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    isValid = false;
                    field.classList.add('error');
                    showFieldError(field, 'Field ini wajib diisi');
                } else {
                    field.classList.remove('error');
                    removeFieldError(field);
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                showToast('Mohon lengkapi semua field yang wajib diisi', 'error');
            }
        });
    });
}

function showFieldError(field, message) {
    removeFieldError(field);
    const errorDiv = document.createElement('div');
    errorDiv.className = 'field-error';
    errorDiv.textContent = message;
    errorDiv.style.color = '#ef4444';
    errorDiv.style.fontSize = '0.875rem';
    errorDiv.style.marginTop = '0.25rem';
    field.parentNode.appendChild(errorDiv);
}

function removeFieldError(field) {
    const existingError = field.parentNode.querySelector('.field-error');
    if (existingError) {
        existingError.remove();
    }
}

// Image Preview
function initImagePreviews() {
    const imageInputs = document.querySelectorAll('input[type="file"]');
    imageInputs.forEach(input => {
        input.addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (e) => {
                    const preview = document.querySelector('.image-preview');
                    if (preview) {
                        preview.innerHTML = `<img src="${e.target.result}" alt="Preview">`;
                    }
                };
                reader.readAsDataURL(file);
            }
        });
    });
}

// Custom Radio Buttons
function initCustomRadios() {
    const radios = document.querySelectorAll('.custom-radio');
    radios.forEach(radio => {
        radio.addEventListener('click', () => {
            const input = radio.querySelector('input[type="radio"]');
            if (input) {
                input.checked = true;
                document.querySelectorAll('.custom-radio').forEach(r => r.classList.remove('selected'));
                radio.classList.add('selected');
            }
        });
    });
}

// Tabs
function initTabs() {
    const tabs = document.querySelectorAll('.tab');
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            const tabContainer = tab.closest('.tabs');
            tabContainer.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            tab.classList.add('active');
            
            const target = tab.dataset.target;
            if (target) {
                document.querySelectorAll('.tab-content').forEach(content => {
                    content.classList.remove('active');
                });
                document.querySelector(target).classList.add('active');
            }
        });
    });
}

// Format Rupiah
function formatRupiah(amount) {
    return 'Rp ' + amount.toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
}

// Toast Notifications
function showToast(message, type = 'success') {
    const container = document.querySelector('.toast-container') || createToastContainer();
    
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerHTML = `
        <span>${message}</span>
    `;
    
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateX(100px)';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

function createToastContainer() {
    const container = document.createElement('div');
    container.className = 'toast-container';
    document.body.appendChild(container);
    return container;
}

// Smooth Scroll
function smoothScroll(target) {
    const element = document.querySelector(target);
    if (element) {
        element.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
}

// Copy to Clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showToast('Berhasil disalin ke clipboard!', 'success');
    }).catch(() => {
        showToast('Gagal menyalin', 'error');
    });
}

// Confirm Dialog
function confirmDialog(message, callback) {
    if (confirm(message)) {
        callback();
    }
}

// Loading State
function setLoading(button, isLoading) {
    if (isLoading) {
        button.disabled = true;
        button.dataset.originalText = button.innerHTML;
        button.innerHTML = '<span class="loading"></span> Loading...';
    } else {
        button.disabled = false;
        button.innerHTML = button.dataset.originalText;
    }
}

// Print Function
function printElement(elementId) {
    const element = document.getElementById(elementId);
    const printWindow = window.open('', '_blank');
    printWindow.document.write(`
        <html>
        <head>
            <title>Cetak</title>
            <style>
                body { font-family: Arial, sans-serif; padding: 20px; }
                @media print { body { print-color-adjust: exact; } }
            </style>
        </head>
        <body>${element.innerHTML}</body>
        </html>
    `);
    printWindow.document.close();
    printWindow.print();
}

// Export to CSV
function exportToCSV(data, filename) {
    const csv = convertToCSV(data);
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    window.URL.revokeObjectURL(url);
}

function convertToCSV(data) {
    if (data.length === 0) return '';
    const headers = Object.keys(data[0]);
    const rows = data.map(obj => headers.map(header => obj[header]).join(','));
    return [headers.join(','), ...rows].join('\n');
}

// Local Storage Helpers
const storage = {
    get: (key) => {
        const item = localStorage.getItem(key);
        return item ? JSON.parse(item) : null;
    },
    set: (key, value) => {
        localStorage.setItem(key, JSON.stringify(value));
    },
    remove: (key) => {
        localStorage.removeItem(key);
    }
};

// Initialize on page load
window.TRIXEL = {
    formatRupiah,
    showToast,
    copyToClipboard,
    confirmDialog,
    setLoading,
    storage
};

// Console welcome message
console.log('%c TRIXEL Book Marketplace ', 'background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; font-size: 24px; font-weight: bold; padding: 10px 20px; border-radius: 8px;');
console.log('%c Selamat datang di TRIXEL! ', 'color: #667eea; font-size: 14px;');

/* ===========================================
   Hover Animation
=========================================== */

document.addEventListener("DOMContentLoaded",()=>{

document.querySelectorAll(".hover-lift").forEach(card=>{

card.addEventListener("mouseenter",()=>{

card.style.transform="translateY(-8px)";

});

card.addEventListener("mouseleave",()=>{

card.style.transform="translateY(0)";

});

});

});

/* Dashboard Animation Delay */

document.addEventListener("DOMContentLoaded", () => {

    document.querySelectorAll(".animate-fade-in").forEach(card => {

        const delay = Number(card.dataset.delay || 0);

        card.style.animationDelay = (delay * 0.1) + "s";

    });

});

/* Sales Chart */

document.querySelectorAll(".sales-bar").forEach(bar=>{

    const height = Number(bar.dataset.height || 0);

    bar.style.height = height + "%";

});

document.querySelectorAll(".progress-bar-fill").forEach(bar=>{

    const width = Number(bar.dataset.width || 0);

    bar.style.width = width + "%";

});