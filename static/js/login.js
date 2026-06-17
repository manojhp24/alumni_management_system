function switchRole(role) {
    // Update hidden input
    document.getElementById('user-role-input').value = role;
    
    // Define active states config
    const roles = {
        alumni: {
            tabId: 'tab-alumni',
            activeClass: 'bg-mit-blue text-white shadow-md shadow-mit-blue/15',
            btnClass: 'bg-mit-blue hover:bg-mit-blue-dark shadow-mit-blue/20 hover:shadow-mit-blue/30',
            focusRing: 'focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10',
            checkbox: 'text-mit-blue focus:ring-mit-blue'
        },
        student: {
            tabId: 'tab-student',
            activeClass: 'bg-mit-orange text-white shadow-md shadow-mit-orange/15',
            btnClass: 'bg-mit-orange hover:bg-mit-orange-dark shadow-mit-orange/20 hover:shadow-mit-orange/30',
            focusRing: 'focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10',
            checkbox: 'text-mit-orange focus:ring-mit-orange'
        },
        admin: {
            tabId: 'tab-admin',
            activeClass: 'bg-mit-green text-white shadow-md shadow-mit-green/15',
            btnClass: 'bg-mit-green hover:bg-mit-green-dark shadow-mit-green/20 hover:shadow-mit-green/30',
            focusRing: 'focus:border-mit-green focus:ring-4 focus:ring-mit-green/10',
            checkbox: 'text-mit-green focus:ring-mit-green'
        }
    };

    // Reset all tabs to inactive styles
    const allTabIds = ['tab-alumni', 'tab-student', 'tab-admin'];
    allTabIds.forEach(id => {
        const el = document.getElementById(id);
        if (el) {
            el.className = "flex-1 text-center py-2.5 rounded-lg text-xs font-black transition-all duration-200 uppercase tracking-wider text-slate-500 hover:text-slate-700 bg-transparent";
        }
    });

    // Set active tab styles
    const activeConfig = roles[role];
    const activeTab = document.getElementById(activeConfig.tabId);
    if (activeTab) {
        activeTab.className = `flex-1 text-center py-2.5 rounded-lg text-xs font-black transition-all duration-200 uppercase tracking-wider ${activeConfig.activeClass}`;
    }

    // Update inputs focus classes
    const inputs = ['username', 'password'];
    inputs.forEach(id => {
        const input = document.getElementById(id);
        if (input) {
            input.className = "block w-full pl-11 pr-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none transition-all duration-200 bg-white " + activeConfig.focusRing;
        }
    });

    // Update submit button
    const submitBtn = document.getElementById('submit-btn');
    if (submitBtn) {
        submitBtn.className = `w-full py-3.5 text-sm font-extrabold text-white rounded-xl shadow-lg transition-all duration-200 hover:-translate-y-0.5 ${activeConfig.btnClass}`;
    }
    
    // Update checkbox text class
    const checkbox = document.getElementById('remember-me');
    if (checkbox) {
        checkbox.className = `h-4.5 w-4.5 border-slate-300 rounded-md transition-colors ${activeConfig.checkbox}`;
    }
}

// Automatically select role based on query parameter
window.addEventListener('DOMContentLoaded', () => {
    const urlParams = new URLSearchParams(window.location.search);
    const roleParam = urlParams.get('role');
    if (roleParam && ['alumni', 'student', 'admin'].includes(roleParam)) {
        switchRole(roleParam);
    } else {
        // Default to alumni
        switchRole('alumni');
    }
});
