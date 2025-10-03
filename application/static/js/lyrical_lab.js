// const { createElement } = require("react");

//Lyric Writing Area element
let increaseFontBtn = document.getElementById('increase-font');
let decreaseFontBtn = document.getElementById('decrease-font');
let lyricsInput = document.getElementById('lyrics-area');
let initialFontSize = 2; //rem

//Word Search Section elements
let searchWord = document.getElementById('word-input')
let searchTypeOptions = document.getElementById('search-type')
let selectedOption = searchTypeOptions.options[searchTypeOptions.selectedIndex];
let text = selectedOption.text;
let searchBtn = document.getElementById('search-btn');
let resultsList = document.getElementById('results-list');

//Save lyrics
let saveLyricsBtn = document.getElementById('save-lyrics');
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

searchBtn.addEventListener('click', async () => {
    let words = await fetchWords(text, searchWord.value);
    resultsList.innerHTML = "";
    words.forEach(word => {
        let li = document.createElement('li');
        li.innerText = word["word"];
        resultsList.appendChild(li);
    });
})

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
            console.log("Lyrics saved successfully!");
        } else {
            console.error("Error saving lyrics:", response.status);
        }
    }).catch(error => console.error("Fetch error:", error));
}

lyricsInput.addEventListener('input', countWords);
lyricsInput.addEventListener('input', countSyllables);
saveLyricsBtn.addEventListener('click', saveLyrics);
