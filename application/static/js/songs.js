//filter related
let filterBtn = document.getElementById("apply-filters");
let genreFilter = document.getElementById("genre-filter");
let moodFilter = document.getElementById("mood-filter");
let dateFilter = document.getElementById("date-filter");
let albumFilter = document.getElementById("album-filter")

//song edit related
let editBtns = document.querySelectorAll('.open-ll');

//critique song
let critiqueBtns = document.querySelectorAll(".critique")
let removeBtns = document.querySelectorAll(".remove");
// let results = document.querySelector(".res")

// Confirm-delete modal logic
const confirmModal = document.getElementById('confirm-modal');
const confirmYes = document.getElementById('confirm-yes');
const confirmCancel = document.getElementById('confirm-cancel');
let _pendingSongId = null;

// genre = genreFilter.value;
// console.log(genre);

//pages 
let pageBtn = document.querySelector('.page-link');
// console.log('the page number is ', pageBtn.dataset.page)


// function removeResults(ele) {
//     let res = ele.parentElement;
//     console.log(res);
// }

function applyFilter () {
    const data = {
        "genre": genreFilter.value,
        "mood": moodFilter.value,
        "date": dateFilter.value,
        "album": albumFilter.value,
        "page": 1
    };

    fetch('/filter', {
        method: 'POST',
        headers:{
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)

    }).then(response => response.text())
      .then(html => {
          document.querySelector('.songs-list').innerHTML = html;
          attachHandlers();
      });
}

// attachHandlers: bind dynamic controls after HTML replacement
function attachHandlers() {
  // re-bind delete buttons
  bindDeleteButtons();

  // rebind critique buttons
  document.querySelectorAll('.critique').forEach(btn => {
    btn.onclick = null;
    btn.addEventListener('click', function () {
      const songCard = this.closest('.song-card');
      const results = songCard.querySelector('.res');
      const resultsDisplay = results.querySelector('.results');
      results.classList.remove('off'); results.classList.add('on');
      results.classList.add('loading');
      const lyrics = songCard.querySelector('.lyrics').innerText;
      fetch('/lyrics-critique', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({lyrics})
      }).then(r=>r.json())
        .then(json => resultsDisplay.innerText = json.critique || '')
        .catch(()=> resultsDisplay.innerText = "Error")
        .finally(()=> results.classList.remove('loading'));
    });
  });

  // rebind edit buttons
  document.querySelectorAll('.open-ll').forEach(btn => {
    btn.onclick = null;
    btn.addEventListener('click', function () {
      const card = this.closest('.song-card');
      const data = {
        song_name: card.querySelector('h3')?.innerText || '',
        song_artist: card.querySelector('.artist-name span')?.innerText || '',
        song_genre: card.querySelector('.genre span')?.innerText || '',
        song_mood: card.querySelector('.mood span')?.innerText || '',
        song_album: card.querySelector('p strong + span')?.innerText || '',
      };
      fetch('/edit-song', {
        method:'POST',
        headers:{'Content-Type':'application/json'},
        body: JSON.stringify(data)
      }).then(r=>r.json())
        .then(json => { if (json.redirect) window.location.href = json.redirect; });
    });
  });

  // rebind remove buttons behavior (hide results)
  document.querySelectorAll('.remove').forEach(ele => {
    ele.onclick = null;
    ele.addEventListener('click', function () {
      const res = this.parentElement;
      res.querySelector('.results')?.classList.add("off");
      res.querySelector('.remove')?.classList.add("off");
      res.classList.remove("on");
      res.classList.add("off");
    });
  });
}

// pagination handling (delegated) — ensure .songs-list exists
// const songsListContainer = document.querySelector('.songs-list');
// if (songsListContainer) {
//   songsListContainer.addEventListener('click', function(e){
//     const btn = e.target.closest('.page-link');
//     if (!btn) return;
//     const page = parseInt(btn.dataset.page, 10) || 1;

//     const data = {
//       genre: document.getElementById('genre-filter')?.value || '',
//       mood: document.getElementById('mood-filter')?.value || '',
//       date: document.getElementById('date-filter')?.value || '',
//       album: document.getElementById('album-filter')?.value || '',
//       page
//     };

//     fetch('/filter', {
//       method:'POST',
//       headers:{'Content-Type':'application/json'},
//       body: JSON.stringify(data)
//     }).then(r=>r.text())
//       .then(html => {
//         document.querySelector('.songs-list').innerHTML = html;
//         attachHandlers();
//       });
//   });
// }

// initial attach for server-rendered page
attachHandlers();


if (critiqueBtns && critiqueBtns.length) {
    critiqueBtns.forEach(ele => {
        ele.addEventListener('click', function () {
            const parent = this.parentElement.parentElement;
            const results = this.parentElement.nextElementSibling;
            let song_lyrics = parent.children[5].innerText;

            let resultsDisplay = results.children[0];
            // let loadingAnime = results.children[1];
            resultsDisplay.innerText = "";
            let resBtn = results.children[1];
            if (resultsDisplay.classList.contains('off')){
                console.log('contains off')
                resultsDisplay.classList.remove('off')
            }
            
            if (resBtn.classList.contains('off')) {
                resBtn.classList.remove('off');
            }

            if (results.classList.contains('off')) {
                results.classList.remove('off');
                results.classList.add('on');
            }
            console.log(resBtn);

            
            let data = { "lyrics": song_lyrics }
            results.classList.add('loading');

            fetch('/lyrics-critique', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            }).then(response => response.json())
                .then(data => { 
                    console.log('successful');
                    resultsDisplay.innerText = data['critique'];
                })
                .catch(error => {
                    console.log(`Error occurred: ${error}`)
                    resultsDisplay = "Couldn't send request, please check you internet connection";
                }).finally(() => {
                    results.classList.remove('loading');
            })
            
        })
    })
}

// if (delBtns && delBtns.length) {
//     delBtns.forEach(element => {
//         element.addEventListener('click', function () {
           
//             let songCard = this.parentElement.parentElement;
//             // let html = '<div class="model display"><button>Are you sure?</button><div class="btn-container"><button>Cancel</button><button>Yes</button></div></div>'
            
//             const songName = songCard.children[0].innerText;
//             const artist = songCard.children[1].children[1].innerText;
//             const genre = songCard.children[2].children[1].innerText;
//             const mood = songCard.children[3].children[1].innerText;
//             const album = songCard.children[4].children[1].innerText;
//             const lyrics = songCard.children[5].innerText;

//             const data = {};
//             if (songName) data['song_name'] = songName;
//             if (artist) data['song_artist'] = artist;
//             if (genre) data['song_genre'] = genre;
//             if (mood) data['song_mood'] = mood;
//             if (album) data['song_album'] = album;
//             if (lyrics) data['song_lyrics'] = lyrics;
            // songCard.innerHTML = "";     
            // songCard.backGroundColor = "transparent";
            // songCard.innerHTML = html;
        //     fetch('/delete-song', {
        //         method: 'POST',
        //         headers:{
        //             'Content-Type': 'application/json'
        //         },
        //         body: JSON.stringify(data)
        //     }).then(res => res.json())
        //         .then(data => {
        //         console.log('data sent')
        //     })
        //         .catch(err => {
        //         console.log('there has been error')
        //         }).finally(() => {
        //             msg = `<h3>song deleted</h3>`;
        //             songCard.innerHTML = msg;
        //     })
//         })
//     });
// }
// use delegated selection in case buttons are rendered dynamically
function bindDeleteButtons() {
  const deleteBtns = document.querySelectorAll('.delete-btn');
  deleteBtns.forEach(btn => {
    // avoid binding twice
    if (btn.dataset._bound) return;
    btn.dataset._bound = "1";
    btn.addEventListener('click', (e) => {
      _pendingSongId = btn.dataset.songId;
      // show modal
      confirmModal.classList.remove('hidden');
      confirmModal.setAttribute('aria-hidden', 'false');
    });
  });
}

// hide modal helper
function hideModal() {
  confirmModal.classList.add('hidden');
  confirmModal.setAttribute('aria-hidden', 'true');
  _pendingSongId = null;
}

if (confirmCancel) {
  confirmCancel.addEventListener('click', hideModal);
}

// confirm delete -> send request then remove card from DOM
if (confirmYes) {
  confirmYes.addEventListener('click', () => {
    if (!_pendingSongId) return hideModal();

    fetch('/delete-song', {
      method: 'POST', // or 'DELETE' depending on your route
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ song_id: _pendingSongId })
    })
    .then(res => {
      if (!res.ok) throw new Error('Delete failed');
      return res.json().catch(()=>({}));
    })
    .then(() => {
      // remove the corresponding song card
      const card = document.querySelector(`.delete-btn[data-song-id="${_pendingSongId}"]`)?.closest('.song-card');
      if (card) card.remove();
    })
    .catch(err => {
      console.error('Delete error:', err);
      // optionally notify user of error
    })
    .finally(() => hideModal());
  });
}

// initial bind and re-bind after dynamic updates
bindDeleteButtons();


if (removeBtns && removeBtns.length) {
    removeBtns.forEach(ele => {
        ele.addEventListener('click', function () {
            const res = this.parentElement;
            res.children[0].classList.add("off")
            res.children[1].classList.add("off")
            res.classList.remove("on")
            res.classList.add("off")
        });
    });
}
filterBtn.addEventListener('click', applyFilter);

editBtns.forEach(editBtn => {
    editBtn.addEventListener('click', function () {
    let data = {};
    const songCard = this.parentElement.parentElement;
    const songName = songCard.children[0].innerText;
    const artist = songCard.children[1].children[1].innerText;
    const genre = songCard.children[2].children[1].innerText;
    const mood = songCard.children[3].children[1].innerText;
    const album = songCard.children[4].children[1].innerText;
    const lyrics = songCard.children[5].innerText;

    if (songName) data['song_name'] = songName;
    if (artist) data['song_artist'] = artist;
    if (genre) data['song_genre'] = genre;
    if (mood) data['song_mood'] = mood;
    if (album) data['song_album'] = album;
    if (lyrics) data['song_lyrics'] = lyrics;

    fetch('/edit-song', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(json => {
        if (json.redirect) {
            
            window.location.href = json.redirect;
        }
    })
    .catch(err => console.error('Edit request failed', err));
});
    
});

// pageBtn.addEventListener('click', function () {
//     const data = { 'page': pageBtn.dataset.page };

//     fetch('/display songs', {
//         method: 'POST',
//         headers: { 'Content-Type': 'application/json' },
//         body: JSON.stringify(data)
//     })
//     .then(res => res.json())
//     .then(json => {
//         if (json.redirect) {
            
//             window.location.href = json.redirect;
//         }
//     })
//     .catch(err => console.error('Edit request failed', err));

// })

