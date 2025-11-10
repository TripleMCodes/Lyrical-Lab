//notications
let msgBox = document.querySelector(".notifications")
let notyTimeout;

//Lyric Writing Area element
let increaseFontBtn = document.getElementById('increase-font');
let decreaseFontBtn = document.getElementById('decrease-font');
let lyricsInput = document.getElementById('lyrics-area');
let critiqueBtn = document.getElementById('critique-lyrics');
let initialFontSize = 2; //rem

//Word Search Section elements
let searchWord = document.getElementById('word-input')
let searchTypeOptions = document.getElementById('search-type');
let searchBtn = document.getElementById('search-btn');
let resultsList = document.getElementById('results-list');

// notification functions
function removeMsg() {
    msgBox.classList.remove('on');
    msgBox.classList.add('off');
}
function notify(notification) {
    clearTimeout(notyTimeout);
    msgBox.classList.remove('off');
    msgBox.classList.add('on');
    msgBox.children[0].innerText = notification;
    notyTimeout = setTimeout(removeMsg, 5000);
}
// helper to get current selected option text
function getSelectedSearchText() {
    const sel = searchTypeOptions.options[searchTypeOptions.selectedIndex];
    return sel ? sel.text : '';

}
function generateLyrics() {

    let data = {};
    if (genre) {
        data['genre'] = genre.value || 'pop';
    }
    data['lyric'] = searchWord.value;

    fetch('/generate-lyrics', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    }).then(response => response.json())
    .then(data =>{
        resultsList.innerHTML = "";
        let li = document.createElement('li');
        li.innerText = data["lyrics"];
        resultsList.appendChild(li);
        searchWord.value = ""
    })
    .catch(err => {
        let n = 'There has been an error' + err;
        searchWord.value = ""
        notify(n)
        return ""
    })
}


searchBtn.addEventListener('click', async () => {
    const type = getSelectedSearchText();
    if (type != 'Generate lyrics') {
        let words = await fetchWords(type, searchWord.value);
        resultsList.innerHTML = "";
        words.forEach(word => {
            let li = document.createElement('li');
            li.innerText = word["word"];
            resultsList.appendChild(li);
            searchWord.value = ""
        });
    }
    else {
        generateLyrics();
        // console.log(lyrics);
    }
});

//Save lyrics
let saveLyricsBtn = document.getElementById('save-lyrics');
const updateBtn = document.getElementById('update-lyrics');
let songNameInput = document.getElementById('song-name');
let artist = document.getElementById('artist');
let genre = document.getElementById('genre');
let mood = document.getElementById('mood');
let album = document.getElementById('album');


//counter
let wordCounter = document.getElementById('word-counter');
let syllableCountlist = document.querySelector('.counters');


increaseFontBtn.addEventListener('click', () => {
    initialFontSize = initialFontSize + 1;
    lyricsInput.style.fontSize = `${initialFontSize}rem`;
})

decreaseFontBtn.addEventListener('click', () => {
    initialFontSize = initialFontSize - 1;
    lyricsInput.style.fontSize = `${initialFontSize}rem`;
})

async function fetchWords(type, word) {
    let url = '';
    // word = word.toLowerCase();
    console.log('the type and word ', word, type)
    switch (type) {
        case "Rhyme":
            url = `https://api.datamuse.com/words?rel_rhy=${word}`;
            break;
        case "Synonym":
            url = `https://api.datamuse.com/words?rel_syn=${word}`;
            break;
        case "Related":
            url = `https://api.datamuse.com/words?rel_trg=${word}`;
            break;
        case "Homophone":
            url = `https://api.datamuse.com/words?rel_hom=${word}`;
            break;
        default:
            console.error("Unsupported type:", type);
            return [];
    }

    let res = await fetch(url);
    if (!res.ok) {
        console.error("HTTP Error:", res.status);
        return [];
    }

    let data = await res.json();
    // console.log(data);
    return data;
}

function countWords() {
    let wordArr = lyricsInput.value.split(/\s+/).filter(word => word.length > 0);
    console.log('the array: ', wordArr, 'the length: ', wordArr.length)
    wordCounter.innerText = `${wordArr.length}`
}

function countSyllables() {
    let lines = lyricsInput.value.split(/\r?\n/);
    fetch('/count-syllables', {
        method: 'POST',
        headers: {
            "Content-Type": "application/json"
        },
        body:JSON.stringify(lines)
    }).then(response => response.json())
        .then(data => {
            // console.log(data);
            addSyllableCount(data);
        })
    .catch(error => console.log(error))
}

function addSyllableCount(data) {
    syllableCountlist.innerHTML = "";
    data.forEach(line => {
        let li = document.createElement('li');
        let lineNumber = data.indexOf(line) + 1;
        li.innerText = `line ${lineNumber}: ${line[1]}`;
        syllableCountlist.appendChild(li);
    });
}

function saveLyrics() {
    let lyrics = lyricsInput.value;
    let songName = songNameInput.value;
    let artistName = artist.value;
    let songGenre = genre.value;
    let song_mood = mood.value;
    let albumValue = album.value;

    // Build data object, only including non-empty fields
    let data = {
        "song-name": songName,
        "artist": artistName,
        "genre": songGenre,
        "lyrics": lyrics
    };
    if (song_mood) data["mood"] = song_mood;
    if (albumValue) data["album"] = albumValue;

    fetch('/save-lyrics', {
        method: 'POST',
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    }).then(response => {
        if (response.ok) {
            let n = "song saved successfully!";
            notify(n);
        } else {
            notify("couldn't save lyrics")
        }
    }).catch(error => console.error("Fetch error:", error));
}

function updateLyrics() {
    let data = {};
    let lyrics = lyricsInput.value;
    let songName = songNameInput.value;
    let artistName = artist.value;
    let songGenre = genre.value;
    let song_mood = mood.value;
    let albumValue = album.value;
    let song_id = updateBtn.dataset.songId; 

    if (lyrics) data['song_lyrics'] = lyrics
    else {
        let n = 'Cannot save, lyrics empty';
        notify(n);
    }
    if (songName) data['song_name'] = songName
    else {
        let n = 'Cannot save, song name empty';
        notify(n);
    }
    if (artistName) data['song_artist'] = artistName
    else {
        let n = 'Cannot save, artist empty';
        notify(n);
    }
    if (songGenre) data['song_genre'] = songGenre
    else {
        let n = 'Cannot save, genre empty';
        notify(n);
    }
    if (song_mood) data['song_mood'] = song_mood
    else {
        let n = 'Cannot save, mood empty';
        notify(n);
    }
    if (albumValue) data['song_album'] = albumValue
    if (song_id) data['song_id'] = song_id;

     fetch('/update-song', {
        method: 'POST',
        headers: { 
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    }).then(response => {
        if (response.ok) {
            n = "song successfully updated";
            notify(n);
        }
        else {
            let n = "Couldn't update song please try again";
            notify(n);
        }
    }).catch(err => {
        console.log(`there was an error ${err}`);
    })
}

let saveStateTimeout;
function saveState() {
    let data = {};
    let lyrics = lyricsInput.value;
    let songName = songNameInput.value;
    let artistName = artist.value;
    let songGenre = genre.value;
    let song_mood = mood.value;
    let albumValue = album.value;

    if (lyrics) data['song_lyrics'] = lyrics;
    if (songName) data['song_name'] = songName;
    if (artistName) data['song_artist'] = artistName;
    if (songGenre) data['song_genre'] = songGenre;
    if (song_mood) data['song_mood'] = song_mood;
    if (albumValue) data['song_album'] = albumValue;

    fetch('/statefold', {
        method: 'POST',
        headers: { 
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    }).then(response => {
        if (response.ok) {
            // let n = songName + " saved!";
            // notify(n);
            return
        }
        else {
            n = 'an error, occurred could not  save song';
            notify(n);
        }
    }).catch(err => {
        console.log(`there was an error ${err}`);
    })
    
}

function critiqueLyrics() {
    let lyrics = lyricsInput.value;
    let data = {};
    data['lyrics'] = lyrics;

    fetch('/lyrics-critique', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    }).then(response => response.json())
        .then(data => {
            console.log('successful');
            resultsList.innerHTML = "";
            let li = document.createElement('li');
            li.innerText = data['critique'];
            resultsList.appendChild(li);
        })
        .catch(error => {
        console.log(`Error occurred: ${error}`)
    })
}
 

lyricsInput.addEventListener('input', countWords);
lyricsInput.addEventListener('input', () => {
    clearTimeout(saveStateTimeout);
    saveStateTimeout = setTimeout(saveState, 3000); 
});
lyricsInput.addEventListener('input', countSyllables);
if (saveLyricsBtn) {
    saveLyricsBtn.addEventListener('click', saveLyrics);
}
if (updateBtn) {
  const songId = updateBtn.dataset.songId; // string or undefined
  updateBtn.addEventListener('click', updateLyrics)
}
critiqueBtn.addEventListener('click', critiqueLyrics);


searchTypeOptions.addEventListener('change', () => {
    console.log('search type changed to:', getSelectedSearchText());
    let text = getSelectedSearchText()
    if (text === 'Generate lyrics') {
        searchBtn.innerText = 'generate lyrics';
        searchWord.placeholder = 'enter a lyric';
    }
})

window.onload = function() {
    fetch('/statefold', {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json'
        }
    }).then(response => response.json())
        .then(data => {
            songNameInput.value = data['song_name'];
            artist.value = data['song_artist'];
            genre.value = data['song_genre'];
            mood.value = data['song_mood'];
            album.value = data['song_album'];
            lyricsInput.value = data['song_lyrics'];
            console.log(data['song_lyrics'])
            console.log('all is well');
        })
        .catch(err => {
        console.log(`there was an error ${err}`);
    });
};

