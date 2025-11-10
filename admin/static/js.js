



// minimal client hooks: attach handlers after load
// document.addEventListener('DOMContentLoaded', () => {
//     document.getElementById('song-search-btn')?.addEventListener('click', () => {
//     const q = document.getElementById('song-search').value || '';
//     // perform fetch to search (implement endpoint on backend)
//     fetch('{{ url_for("admin.search_songs") }}' + '?q=' + encodeURIComponent(q))
//         .then(r => r.text()).then(html => {
//         document.querySelector('#songs-table tbody').innerHTML = html;
//         }).catch(()=>{});
//     });

//     document.querySelectorAll('.delete-song').forEach(btn => {
//     btn.addEventListener('click', () => {
//         const id = btn.dataset.id;
//         if (!confirm('Delete song #' + id + '?')) return;
//         fetch('{{ url_for("admin.delete_song") }}', {
//         method:'POST', headers:{'Content-Type':'application/json'},
//         body: JSON.stringify({ song_id: id })
//         }).then(r=>r.json()).then(()=> btn.closest('tr')?.remove()).catch(()=>{});
//     });
//     });

//     document.querySelectorAll('.edit-song').forEach(btn => {
//     btn.addEventListener('click', () => {
//         const id = btn.dataset.id;
//         window.location.href = '{{ url_for("home.lyrical_lab") }}?song_id=' + encodeURIComponent(id);
//     });
//     });

//     document.getElementById('export-csv')?.addEventListener('click', () => {
//     window.location.href = '{{ url_for("admin.export_csv") }}';
//     });

//     document.getElementById('clear-drafts')?.addEventListener('click', () => {
//     if (!confirm('Clear all drafts?')) return;
//     fetch('{{ url_for("admin.clear_drafts") }}', { method:'POST' }).then(()=>alert('Drafts cleared')).catch(()=>{});
//     });
// });
