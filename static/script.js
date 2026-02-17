document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('searchInput');
    const categoryFilter = document.getElementById('categoryFilter');
    const cards = document.querySelectorAll('.card');
    const noResults = document.getElementById('noResults');

    function filterTalks() {
        const query = searchInput.value.toLowerCase();
        const category = categoryFilter.value;
        let visibleCount = 0;

        cards.forEach(card => {
            const title = card.dataset.title.toLowerCase();
            const speakers = card.dataset.speakers.toLowerCase();
            const cardCategory = card.dataset.category;
            
            const matchesSearch = title.includes(query) || speakers.includes(query);
            const matchesCategory = category === 'all' || cardCategory === category;

            if (matchesSearch && matchesCategory) {
                card.classList.remove('hidden');
                visibleCount++;
            } else {
                card.classList.add('hidden');
            }
        });

        if (visibleCount === 0) {
            noResults.classList.remove('hidden');
        } else {
            noResults.classList.add('hidden');
        }
    }

    searchInput.addEventListener('input', filterTalks);
    categoryFilter.addEventListener('change', filterTalks);
});
