let filterBtn = document.getElementById("apply-filters");
let genreFilter = document.getElementById("genre-filter");
let moodFilter = document.getElementById("mood-filter");
let dateFilter = document.getElementById("date-filter");
let albumFilter = document.getElementById("album-filter")




// genre = genreFilter.value;
// console.log(genre);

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

filterBtn.addEventListener('click', applyFilter)