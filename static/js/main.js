// Main JavaScript file for gov.br theme functionality

document.addEventListener('DOMContentLoaded', function() {
    initializeFormValidation();
    initializeFlashMessages();
    initializeDynamicDates();
});

// Header functionality
function initializeHeaderFunctionality() {
    // Search toggle
    const searchToggle = document.getElementById('search-toggle-btn');
    const searchBar = document.getElementById('search-bar');
    const searchClose = document.getElementById('search-close-btn');
    const searchInput = document.getElementById('header-search-input');

    if (searchToggle && searchBar) {
        searchToggle.addEventListener('click', function() {
            searchBar.classList.toggle('hidden');
            if (!searchBar.classList.contains('hidden')) {
                searchInput.focus();
            }
        });
    }

    if (searchClose) {
        searchClose.addEventListener('click', function() {
            searchBar.classList.add('hidden');
            searchInput.value = '';
        });
    }

    // Header search functionality
    const headerSearchBtn = document.getElementById('header-search-btn');
    if (headerSearchBtn) {
        headerSearchBtn.addEventListener('click', function() {
            const query = searchInput.value.trim();
            if (query) {
                // In a real application, this would redirect to search results
                console.log('Searching for:', query);
                alert('Funcionalidade de busca será implementada em breve.');
            }
        });
    }

    // Search on Enter key
    if (searchInput) {
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                headerSearchBtn.click();
            }
        });
    }

    // Voice search placeholder
    const voiceSearchBtn = document.getElementById('voice-search-btn');
    if (voiceSearchBtn) {
        voiceSearchBtn.addEventListener('click', function() {
            alert('Funcionalidade de busca por voz será implementada em breve.');
        });
    }

    // Menu and accessibility buttons
    const menuBtn = document.getElementById('menu-btn');
    const accessibilityBtn = document.getElementById('accessibility-btn');
    const appsBtn = document.getElementById('apps-btn');

    if (menuBtn) {
        menuBtn.addEventListener('click', function() {
            alert('Menu lateral será implementado em breve.');
        });
    }

    if (accessibilityBtn) {
        accessibilityBtn.addEventListener('click', function() {
            alert('Opções de acessibilidade serão implementadas em breve.');
        });
    }

    if (appsBtn) {
        appsBtn.addEventListener('click', function() {
            alert('Menu de aplicativos será implementado em breve.');
        });
    }
}

// Share buttons functionality
function initializeShareButtons() {
    const shareButtons = document.querySelectorAll('.share-btn');
    
    shareButtons.forEach(button => {
        button.addEventListener('click', function() {
            const platform = this.dataset.platform;
            const url = window.location.href;
            const title = document.title;
            
            let shareUrl = '';
            
            switch(platform) {
                case 'facebook':
                    shareUrl = `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(url)}`;
                    break;
                case 'twitter':
                    shareUrl = `https://twitter.com/intent/tweet?url=${encodeURIComponent(url)}&text=${encodeURIComponent(title)}`;
                    break;
                case 'whatsapp':
                    shareUrl = `https://wa.me/?text=${encodeURIComponent(title + ' ' + url)}`;
                    break;
                case 'link':
                    copyToClipboard(url);
                    showNotification('Link copiado para a área de transferência!');
                    return;
                default:
                    return;
            }
            
            if (shareUrl) {
                window.open(shareUrl, '_blank', 'width=600,height=400');
            }
        });
    });
}

// Copy to clipboard functionality
function copyToClipboard(text) {
    if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text);
    } else {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = text;
        textArea.style.position = 'fixed';
        textArea.style.left = '-999999px';
        textArea.style.top = '-999999px';
        document.body.appendChild(textArea);
        textArea.focus();
        textArea.select();
        document.execCommand('copy');
        textArea.remove();
    }
}

// Form validation
function initializeFormValidation() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!validateForm(this)) {
                e.preventDefault();
            }
        });
        
        // Real-time validation
        const inputs = form.querySelectorAll('input, select, textarea');
        inputs.forEach(input => {
            input.addEventListener('blur', function() {
                validateField(this);
            });
        });
    });
}

// Form validation logic
function validateForm(form) {
    let isValid = true;
    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    
    inputs.forEach(input => {
        if (!validateField(input)) {
            isValid = false;
        }
    });
    
    return isValid;
}

// Field validation
function validateField(field) {
    const value = field.value.trim();
    const fieldType = field.type;
    let isValid = true;
    let message = '';
    
    // Clear previous error
    clearFieldError(field);
    
    // Required field validation
    if (field.hasAttribute('required') && !value) {
        isValid = false;
        message = 'Este campo é obrigatório.';
    }
    
    // Email validation
    if (fieldType === 'email' && value) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(value)) {
            isValid = false;
            message = 'Email inválido.';
        }
    }
    
    // Phone validation
    if (field.name === 'phone' && value) {
        const phoneRegex = /^\(\d{2}\)\s\d{4,5}-\d{4}$/;
        if (!phoneRegex.test(value)) {
            isValid = false;
            message = 'Telefone deve estar no formato (11) 99999-9999.';
        }
    }
    
    // CPF validation
    if (field.name === 'cpf' && value) {
        if (!validateCPF(value)) {
            isValid = false;
            message = 'CPF inválido.';
        }
    }
    
    // Show error if invalid
    if (!isValid) {
        showFieldError(field, message);
    }
    
    return isValid;
}

// CPF validation function
function validateCPF(cpf) {
    cpf = cpf.replace(/[^\d]+/g, '');
    
    if (cpf.length !== 11 || /^(\d)\1+$/.test(cpf)) {
        return false;
    }
    
    let sum = 0;
    for (let i = 0; i < 9; i++) {
        sum += parseInt(cpf.charAt(i)) * (10 - i);
    }
    let remainder = 11 - (sum % 11);
    if (remainder === 10 || remainder === 11) remainder = 0;
    if (remainder !== parseInt(cpf.charAt(9))) return false;
    
    sum = 0;
    for (let i = 0; i < 10; i++) {
        sum += parseInt(cpf.charAt(i)) * (11 - i);
    }
    remainder = 11 - (sum % 11);
    if (remainder === 10 || remainder === 11) remainder = 0;
    if (remainder !== parseInt(cpf.charAt(10))) return false;
    
    return true;
}

// Show field error
function showFieldError(field, message) {
    field.classList.add('border-red-500');
    
    let errorElement = field.parentNode.querySelector('.field-error');
    if (!errorElement) {
        errorElement = document.createElement('p');
        errorElement.classList.add('field-error', 'text-red-600', 'text-sm', 'mt-1');
        field.parentNode.appendChild(errorElement);
    }
    
    errorElement.textContent = message;
}

// Clear field error
function clearFieldError(field) {
    field.classList.remove('border-red-500');
    
    const errorElement = field.parentNode.querySelector('.field-error');
    if (errorElement) {
        errorElement.remove();
    }
}

// Flash messages functionality
function initializeFlashMessages() {
    const flashMessages = document.querySelectorAll('.alert');
    
    flashMessages.forEach(message => {
        // Auto-hide after 5 seconds
        setTimeout(() => {
            message.style.opacity = '0';
            setTimeout(() => {
                message.remove();
            }, 300);
        }, 5000);
        
        // Add close button
        const closeBtn = document.createElement('button');
        closeBtn.innerHTML = '&times;';
        closeBtn.classList.add('ml-2', 'text-lg', 'font-bold', 'cursor-pointer');
        closeBtn.addEventListener('click', () => {
            message.style.opacity = '0';
            setTimeout(() => {
                message.remove();
            }, 300);
        });
        
        message.appendChild(closeBtn);
    });
}

// Show notification
function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.classList.add('alert', `alert-${type}`, 'fixed', 'top-4', 'right-4', 'z-50', 'max-w-sm');
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.opacity = '0';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// Input formatting
document.addEventListener('DOMContentLoaded', function() {
    // Phone number formatting
    const phoneInputs = document.querySelectorAll('input[name="phone"]');
    phoneInputs.forEach(input => {
        input.addEventListener('input', function(e) {
            let value = e.target.value.replace(/\D/g, '');
            if (value.length >= 11) {
                value = value.replace(/(\d{2})(\d{5})(\d{4})/, '($1) $2-$3');
            } else if (value.length >= 6) {
                value = value.replace(/(\d{2})(\d{4})(\d{0,4})/, '($1) $2-$3');
            } else if (value.length >= 2) {
                value = value.replace(/(\d{2})(\d{0,5})/, '($1) $2');
            }
            e.target.value = value;
        });
    });
    
    // CPF formatting
    const cpfInputs = document.querySelectorAll('input[name="cpf"]');
    cpfInputs.forEach(input => {
        input.addEventListener('input', function(e) {
            let value = e.target.value.replace(/\D/g, '');
            value = value.replace(/(\d{3})(\d{3})(\d{3})(\d{2})/, '$1.$2.$3-$4');
            e.target.value = value;
        });
    });
});

// Accessibility improvements
document.addEventListener('keydown', function(e) {
    // Escape key closes search bar
    if (e.key === 'Escape') {
        const searchBar = document.getElementById('search-bar');
        if (searchBar && !searchBar.classList.contains('hidden')) {
            searchBar.classList.add('hidden');
        }
    }
});

// Print functionality
function printPage() {
    window.print();
}

// Footer functionality
function initializeFooterFunctionality() {
    // Footer expand buttons
    const footerExpandBtns = document.querySelectorAll('.footer-expand-btn');
    footerExpandBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            // This is a placeholder for footer expansion functionality
            // In a real implementation, this would expand/collapse menu sections
            console.log('Footer section expansion not implemented yet');
        });
    });

    // Cookie settings button
    const cookieSettingsBtn = document.getElementById('cookie-settings');
    if (cookieSettingsBtn) {
        cookieSettingsBtn.addEventListener('click', function() {
            showNotification('Configurações de cookies serão implementadas em breve.', 'info');
        });
    }
}

// Dynamic dates functionality
function initializeDynamicDates() {
    const now = new Date();
    
    // Data de publicação: 1 dia anterior às 10h45
    const pubDate = new Date(now);
    pubDate.setDate(pubDate.getDate() - 1);
    pubDate.setHours(10, 45, 0, 0);
    
    // Data de atualização: hoje, 1 hora antes do horário atual
    const updateDate = new Date(now);
    updateDate.setHours(updateDate.getHours() - 1);
    
    // Formatar as datas no padrão brasileiro
    function formatDate(date) {
        const day = String(date.getDate()).padStart(2, '0');
        const month = String(date.getMonth() + 1).padStart(2, '0');
        const year = date.getFullYear();
        const hours = String(date.getHours()).padStart(2, '0');
        const minutes = String(date.getMinutes()).padStart(2, '0');
        
        return `${day}/${month}/${year} ${hours}h${minutes}`;
    }
    
    // Atualizar os elementos se existirem
    const pubDateElement = document.getElementById('pub-date-text');
    const updateDateElement = document.getElementById('update-date-text');
    
    if (pubDateElement) {
        pubDateElement.textContent = formatDate(pubDate);
    }
    
    if (updateDateElement) {
        updateDateElement.textContent = formatDate(updateDate);
    }
}

// Export functions for global use
window.govBr = {
    showNotification,
    copyToClipboard,
    printPage,
    validateCPF,
    initializeDynamicDates
};
