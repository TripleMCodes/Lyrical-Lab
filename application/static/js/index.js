// { import 'fetchWords' from 'lyrical_lab' };
//Word Search Section elements
let searchWord = document.getElementById('word-input')
let searchTypeOptions = document.getElementById('search-type');
let searchBtn = document.getElementById('search-btn');
let resultsList = document.getElementById('results-list');
let genre = 'pop';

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
        searchWord.value = "";
    })
    .catch(err => {
        let n = 'There has been an error' + err;
        // notify(n)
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
        });
    }
    else {
        generateLyrics();
        // console.log(lyrics);
    }
});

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