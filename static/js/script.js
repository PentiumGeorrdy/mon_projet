// Suppression AJAX – marche à 100 % à tous les coups
document.querySelectorAll('.delete-btn').forEach(btn => {
    btn.addEventListener('click', function() {
        if (!confirm('Supprimer cette photo définitivement ?')) return;
        const id = this.dataset.id;
        const card = this.closest('.card');

        fetch(`/supprimer/${id}?ajax=1`)
            .then(r => r.json())
            .then(data => {
                if (data.status === 'success') {
                    card.style.transition = 'all 0.5s ease';
                    card.style.opacity = '0';
                    card.style.transform = 'translateY(40px) scale(0.9)';
                    setTimeout(() => card.remove(), 500);
                }
            });
    });
});