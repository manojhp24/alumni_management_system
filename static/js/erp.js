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
});
