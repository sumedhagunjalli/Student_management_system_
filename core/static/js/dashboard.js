document.addEventListener('DOMContentLoaded', function(){
    // count-up animation
    document.querySelectorAll('[data-count]').forEach(function(el){
        const target = parseInt(el.getAttribute('data-count')||0,10);
        let current = 0;
        const step = Math.max(1, Math.floor(target/30));
        const t = setInterval(()=>{
            current += step;
            if(current >= target){
                el.textContent = target;
                clearInterval(t);
            } else {
                el.textContent = current;
            }
        }, 20);
    });

    // stat card click -> open modal
    document.querySelectorAll('.stat-card.stat-click').forEach(function(card){
        card.addEventListener('click', function(){
            const target = card.getAttribute('data-target');
            if(!target) return;
            const modalEl = document.querySelector(target);
            if(modalEl){
                const bsModal = new bootstrap.Modal(modalEl);
                bsModal.show();
            }
        });
    });

    // Chart removed: dashboard displays animated counters and modals only
});
