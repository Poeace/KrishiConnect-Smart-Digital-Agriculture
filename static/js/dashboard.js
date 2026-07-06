// Krishiconnect - Dashboard JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Sidebar navigation
    const sidebarLinks = document.querySelectorAll('.sidebar-menu li a');
    const sections = document.querySelectorAll('.dashboard-section');
    
    sidebarLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            
            // Update active state in sidebar
            sidebarLinks.forEach(function(l) {
                l.parentElement.classList.remove('active');
            });
            this.parentElement.classList.add('active');
            
            // Scroll to section
            const targetId = this.getAttribute('href').substring(1);
            const targetSection = document.getElementById(targetId);
            
            if (targetSection) {
                targetSection.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });

    // Intersection Observer for section highlighting
    const observerOptions = {
        root: null,
        rootMargin: '-20% 0px -70% 0px',
        threshold: 0
    };

    const sectionObserver = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                const sectionId = entry.target.getAttribute('id');
                
                // Update sidebar active state
                sidebarLinks.forEach(function(link) {
                    link.parentElement.classList.remove('active');
                    if (link.getAttribute('href') === '#' + sectionId) {
                        link.parentElement.classList.add('active');
                    }
                });
            }
        });
    }, observerOptions);

    sections.forEach(function(section) {
        sectionObserver.observe(section);
    });

    // Auto-hide flash messages
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            alert.style.opacity = '0';
            setTimeout(function() {
                alert.remove();
            }, 300);
        }, 5000);
    });

    // Profile form handling
    const profileForm = document.querySelector('.profile-form');
    if (profileForm) {
        profileForm.addEventListener('submit', function(e) {
            const inputs = profileForm.querySelectorAll('input');
            let isValid = true;
            
            inputs.forEach(function(input) {
                if (input.disabled) return;
                
                if (!input.value.trim()) {
                    isValid = false;
                    input.style.borderColor = 'red';
                } else {
                    input.style.borderColor = '#ddd';
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                alert('Please fill in all required fields!');
            }
        });
    }

    // Add data forms handling
    const addDataForms = document.querySelectorAll('.add-data-form form');
    addDataForms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
            let isValid = true;
            
            inputs.forEach(function(input) {
                if (!input.value.trim()) {
                    isValid = false;
                    input.style.borderColor = 'red';
                } else {
                    input.style.borderColor = '#ddd';
                }
            });
            
            if (!isValid) {
                e.preventDefault();
                alert('Please fill in all required fields!');
            }
        });
    });

    // Confirm delete
    const deleteButtons = document.querySelectorAll('.btn-danger');
    deleteButtons.forEach(function(btn) {
        if (btn.getAttribute('onclick') && btn.getAttribute('onclick').includes('confirm')) {
            btn.addEventListener('click', function(e) {
                if (!confirm('Are you sure you want to delete this item?')) {
                    e.preventDefault();
                }
            });
        }
    });

    // Table row hover effect
    const tableRows = document.querySelectorAll('.data-table tbody tr');
    tableRows.forEach(function(row) {
        row.addEventListener('click', function() {
            // Optional: Add row selection functionality
        });
    });

    // Search functionality (for tables)
    const searchInputs = document.querySelectorAll('.search-input');
    searchInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            const table = this.closest('.data-table');
            const rows = table.querySelectorAll('tbody tr');
            
            rows.forEach(function(row) {
                const text = row.textContent.toLowerCase();
                if (text.includes(searchTerm)) {
                    row.style.display = '';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    });

    // Card expand/collapse (optional feature)
    const infoCards = document.querySelectorAll('.info-card');
    infoCards.forEach(function(card) {
        const header = card.querySelector('.card-header');
        if (header) {
            header.style.cursor = 'pointer';
            header.addEventListener('click', function() {
                const body = card.querySelector('.card-body');
                if (body) {
                    body.style.display = body.style.display === 'none' ? 'block' : 'none';
                }
            });
        }
    });

    // Refresh data button (for demo)
    const refreshButtons = document.querySelectorAll('.refresh-btn');
    refreshButtons.forEach(function(btn) {
        btn.addEventListener('click', function() {
            const icon = this.querySelector('i');
            if (icon) {
                icon.classList.add('fa-spin');
                setTimeout(function() {
                    icon.classList.remove('fa-spin');
                }, 1000);
            }
        });
    });

    console.log('Krishiconnect - Dashboard JS loaded');
});

