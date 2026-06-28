document.addEventListener('DOMContentLoaded', () => {
    // Mobile Sidebar Elements
    const openBtn = document.getElementById('open-sidebar-btn');
    const closeBtn = document.getElementById('close-sidebar-btn');
    const mobileSidebar = document.getElementById('mobile-sidebar');
    const backdrop = document.getElementById('mobile-sidebar-backdrop');
    const panel = document.getElementById('mobile-sidebar-panel');

    // Profile Dropdown Elements
    const dropdownBtn = document.getElementById('user-dropdown-btn');
    const dropdownMenu = document.getElementById('user-dropdown-menu');

    // Toggle Mobile Sidebar
    if (openBtn && mobileSidebar && backdrop && panel) {
        openBtn.addEventListener('click', () => {
            mobileSidebar.classList.remove('hidden');
            // Animate overlay backdrop in
            setTimeout(() => {
                backdrop.classList.remove('opacity-0');
                backdrop.classList.add('opacity-100');
                // Slide panel in
                panel.classList.remove('-translate-x-full');
                panel.classList.add('translate-x-0');
            }, 20);
        });
    }

    if (closeBtn && mobileSidebar && backdrop && panel) {
        const closeSidebar = () => {
            backdrop.classList.remove('opacity-100');
            backdrop.classList.add('opacity-0');
            panel.classList.remove('translate-x-0');
            panel.classList.add('-translate-x-full');
            // Hide after transition
            setTimeout(() => {
                mobileSidebar.classList.add('hidden');
            }, 300);
        };
        closeBtn.addEventListener('click', closeSidebar);
        backdrop.addEventListener('click', closeSidebar);
    }

    // Toggle Profile Dropdown
    if (dropdownBtn && dropdownMenu) {
        dropdownBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            dropdownMenu.classList.toggle('hidden');
        });

        // Close dropdown when clicking outside
        document.addEventListener('click', () => {
            if (!dropdownMenu.classList.contains('hidden')) {
                dropdownMenu.classList.add('hidden');
            }
        });
    }

    // ==========================================
    // PREMIUM CONFIRMATION MODAL & TOASTS SYSTEM
    // ==========================================

    let confirmCallback = null;

    function showConfirmModal(message, onConfirm) {
        const modal = document.getElementById('confirm-modal');
        const modalContent = modal ? modal.querySelector('.transform') : null;
        const messageEl = document.getElementById('confirm-modal-message');
        
        if (!modal || !messageEl) return;

        messageEl.textContent = message;
        confirmCallback = onConfirm;

        // Show modal
        modal.classList.remove('hidden');
        setTimeout(() => {
            modal.classList.remove('opacity-0');
            modal.classList.add('opacity-100');
            if (modalContent) {
                modalContent.classList.remove('scale-95');
                modalContent.classList.add('scale-100');
            }
        }, 20);
    }

    function closeConfirmModal() {
        const modal = document.getElementById('confirm-modal');
        const modalContent = modal ? modal.querySelector('.transform') : null;
        if (!modal) return;

        modal.classList.remove('opacity-100');
        modal.classList.add('opacity-0');
        if (modalContent) {
            modalContent.classList.remove('scale-100');
            modalContent.classList.add('scale-95');
        }

        setTimeout(() => {
            modal.classList.add('hidden');
            confirmCallback = null;
        }, 300);
    }

    // Bind confirmation modal buttons
    const cancelBtn = document.getElementById('confirm-modal-cancel');
    const confirmBtn = document.getElementById('confirm-modal-confirm');
    const confirmModal = document.getElementById('confirm-modal');

    if (cancelBtn) cancelBtn.addEventListener('click', closeConfirmModal);
    if (confirmBtn) {
        confirmBtn.addEventListener('click', () => {
            if (confirmCallback) confirmCallback();
            closeConfirmModal();
        });
    }
    if (confirmModal) {
        confirmModal.addEventListener('click', (e) => {
            if (e.target === confirmModal) {
                closeConfirmModal();
            }
        });
    }

    // Helper to dismiss toasts
    function dismissToast(toast) {
        if (!toast.parentNode) return;
        toast.classList.remove('translate-x-0', 'opacity-100');
        toast.classList.add('translate-x-12', 'opacity-0');
        setTimeout(() => {
            toast.remove();
        }, 300);
    }

    // Premium Toast creation
    function showToast(type, message) {
        const container = document.getElementById('toast-container');
        if (!container) return;

        const toast = document.createElement('div');
        toast.className = 'flex items-center gap-3 p-4 rounded-2xl shadow-xl border bg-white text-xs font-bold transition-all duration-300 transform translate-x-12 opacity-0 pointer-events-auto';
        
        let icon = '';
        let borderClass = 'border-slate-100';
        let textClass = 'text-slate-800';
        let iconBgClass = 'bg-slate-100 text-slate-500';
        
        if (type === 'success') {
            borderClass = 'border-emerald-100';
            iconBgClass = 'bg-emerald-50 text-emerald-600';
            icon = `<svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>`;
        } else if (type === 'error' || type === 'danger') {
            borderClass = 'border-rose-100';
            iconBgClass = 'bg-rose-50 text-rose-600';
            icon = `<svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2m7-2a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>`;
        } else if (type === 'warning') {
            borderClass = 'border-amber-100';
            iconBgClass = 'bg-amber-50 text-amber-600';
            icon = `<svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" /></svg>`;
        } else {
            borderClass = 'border-slate-100';
            iconBgClass = 'bg-slate-50 text-slate-600';
            icon = `<svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>`;
        }

        toast.classList.add(borderClass);
        toast.innerHTML = `
            <div class="w-8 h-8 rounded-xl ${iconBgClass} flex items-center justify-center shrink-0">
                ${icon}
            </div>
            <div class="flex-1 ${textClass} font-semibold leading-tight">${message}</div>
            <button type="button" class="text-slate-400 hover:text-slate-600 transition-colors shrink-0">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" /></svg>
            </button>
        `;

        container.appendChild(toast);

        // Close button click handler
        toast.querySelector('button').addEventListener('click', () => {
            dismissToast(toast);
        });

        // Animate in
        setTimeout(() => {
            toast.classList.remove('translate-x-12', 'opacity-0');
            toast.classList.add('translate-x-0', 'opacity-100');
        }, 10);

        // Auto dismiss
        setTimeout(() => {
            dismissToast(toast);
        }, 4000);
    }

    // Automatically convert native confirm dialogues to premium modal triggers
    function convertNativeConfirmations() {
        // Forms with inline onsubmit using confirm()
        document.querySelectorAll('form[onsubmit*="confirm("]').forEach(form => {
            const onsubmitAttr = form.getAttribute('onsubmit');
            const match = onsubmitAttr.match(/confirm\(['"](.*?)['"]\)/);
            if (match && match[1]) {
                const message = match[1];
                form.removeAttribute('onsubmit');
                form.setAttribute('data-confirm', message);
            }
        });

        // Elements with inline onclick using confirm()
        document.querySelectorAll('[onclick*="confirm("]').forEach(el => {
            const onclickAttr = el.getAttribute('onclick');
            const match = onclickAttr.match(/confirm\(['"](.*?)['"]\)/);
            if (match && match[1]) {
                const message = match[1];
                el.removeAttribute('onclick');
                el.setAttribute('data-confirm', message);
            }
        });
    }

    // Run conversion
    convertNativeConfirmations();

    // Remove any static Django alert boxes from rendering and convert them to premium toasts
    document.querySelectorAll('.bg-emerald-50, .bg-rose-50, .bg-amber-50').forEach(el => {
        if (el.textContent && (el.classList.contains('text-emerald-700') || el.classList.contains('text-rose-700') || el.classList.contains('text-amber-700'))) {
            const parent = el.parentElement;
            el.remove();
            if (parent && parent.children.length === 0) {
                parent.remove();
            }
        }
    });

    // Render static page-load Django messages as toasts
    if (window.djangoMessages && window.djangoMessages.length > 0) {
        window.djangoMessages.forEach(msg => {
            showToast(msg.level, msg.message);
        });
    }

    // Global event listener to intercept form submissions requiring confirmation
    document.addEventListener('submit', function (e) {
        const form = e.target;
        if (form.hasAttribute('data-confirm')) {
            if (!form.dataset.confirmed) {
                e.preventDefault();
                const message = form.getAttribute('data-confirm');
                showConfirmModal(message, function () {
                    form.dataset.confirmed = 'true';
                    form.submit();
                });
            }
        }
    });

    // Global click listener to intercept link redirection requiring confirmation
    document.addEventListener('click', function (e) {
        const target = e.target.closest('[data-confirm]');
        if (target && target.tagName === 'A') {
            if (!target.dataset.confirmed) {
                e.preventDefault();
                const message = target.getAttribute('data-confirm');
                showConfirmModal(message, function () {
                    target.dataset.confirmed = 'true';
                    target.click();
                });
            }
        }
    });
});
