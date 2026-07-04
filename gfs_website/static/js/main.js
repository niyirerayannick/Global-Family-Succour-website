// GFS website utilities
document.addEventListener('DOMContentLoaded', () => {
  // Auto-dismiss flash messages after 5s if Alpine is unavailable
  document.querySelectorAll('[data-auto-dismiss]').forEach((el) => {
    setTimeout(() => el.remove(), 5000);
  });
});
