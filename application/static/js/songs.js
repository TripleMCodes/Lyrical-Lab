//filter related
let filterBtn = document.getElementById("apply-filters");
let genreFilter = document.getElementById("genre-filter");
let moodFilter = document.getElementById("mood-filter");
let dateFilter = document.getElementById("date-filter");
let albumFilter = document.getElementById("album-filter")

//song edit related
let editBtns = document.querySelectorAll('#open-ll');

//critique song
let critiqueBtns = document.querySelectorAll("#critique")
let removeBtns = document.querySelectorAll(".remove");
// let results = document.querySelector(".res")



// genre = genreFilter.value;
// console.log(genre);


// function removeResults(ele) {
//     let res = ele.parentElement;
//     console.log(res);
// }

function applyFilter () {
    data = {
        "genre": genreFilter.value,
        "mood": moodFilter.value,
        "date": dateFilter.value,
        "album": albumFilter.value
    }

    fetch('/filter', {
        method: 'POST',
        headers:{
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
        
    }).then(response => response.text())
        .then(html => {
            document.querySelector('.songs-list').innerHTML = html;
            // console.log(html);
    })

}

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
filterBtn.addEventListener('click', applyFilter)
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

