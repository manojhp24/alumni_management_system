function selectRegisterRole(role) {
    document.getElementById('register-role-input').value = role;

    const alumniBtn = document.getElementById('btn-role-alumni');
    const studentBtn = document.getElementById('btn-role-student');
    const alumniFields = document.getElementById('alumni-fields');
    const studentFields = document.getElementById('student-fields');
    const submitBtn = document.getElementById('reg-submit-btn');

    const inputs = [
        'reg-username', 'reg-email', 'reg-branch', 
        'reg-grad-year', 'reg-alumni-phone', 'reg-company', 'reg-designation',
        'reg-roll-number', 'reg-batch', 'reg-student-phone', 
        'reg-password', 'reg-confirm-password'
    ];

    if (role === 'alumni') {
        // Alumni visual button states
        if (alumniBtn) {
            alumniBtn.className = "py-3.5 border-2 rounded-xl flex flex-col items-center justify-center gap-1.5 transition-all duration-300 border-mit-blue bg-mit-blue-light/30 text-mit-blue shadow-md shadow-mit-blue/10";
        }
        if (studentBtn) {
            studentBtn.className = "py-3.5 border-2 rounded-xl flex flex-col items-center justify-center gap-1.5 transition-all duration-300 border-slate-200 hover:border-slate-300 text-slate-500 hover:text-slate-700 bg-transparent";
        }
        
        // Toggle forms sections
        if (alumniFields) alumniFields.classList.remove('hidden');
        if (studentFields) studentFields.classList.add('hidden');

        // Apply focus states rings
        inputs.forEach(id => {
            const input = document.getElementById(id);
            if (input) {
                input.className = "block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none transition-all duration-200 bg-white focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10";
            }
        });

        // Update submit button
        if (submitBtn) {
            submitBtn.className = "w-full py-3.5 text-sm font-extrabold text-white rounded-xl shadow-lg transition-all duration-200 hover:-translate-y-0.5 bg-mit-blue hover:bg-mit-blue-dark shadow-mit-blue/20 hover:shadow-mit-blue/30";
        }
    } else {
        // Student visual button states
        if (studentBtn) {
            studentBtn.className = "py-3.5 border-2 rounded-xl flex flex-col items-center justify-center gap-1.5 transition-all duration-300 border-mit-orange bg-mit-orange-light/30 text-mit-orange shadow-md shadow-mit-orange/10";
        }
        if (alumniBtn) {
            alumniBtn.className = "py-3.5 border-2 rounded-xl flex flex-col items-center justify-center gap-1.5 transition-all duration-300 border-slate-200 hover:border-slate-300 text-slate-500 hover:text-slate-700 bg-transparent";
        }
        
        // Toggle forms sections
        if (studentFields) studentFields.classList.remove('hidden');
        if (alumniFields) alumniFields.classList.add('hidden');

        // Apply focus states rings
        inputs.forEach(id => {
            const input = document.getElementById(id);
            if (input) {
                input.className = "block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none transition-all duration-200 bg-white focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10";
            }
        });

        // Update submit button
        if (submitBtn) {
            submitBtn.className = "w-full py-3.5 text-sm font-extrabold text-white rounded-xl shadow-lg transition-all duration-200 hover:-translate-y-0.5 bg-mit-orange hover:bg-mit-orange-dark shadow-mit-orange/20 hover:shadow-mit-orange/30";
        }
    }
}

// Default to the role set in the hidden input on startup
window.addEventListener('DOMContentLoaded', () => {
    const roleInput = document.getElementById('register-role-input');
    const role = roleInput ? roleInput.value : 'alumni';
    selectRegisterRole(role);
});
