// Auto-dismiss any Django messages after 4 seconds
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.alert').forEach(el => {
    setTimeout(() => el.remove(), 4000);
  });
});
