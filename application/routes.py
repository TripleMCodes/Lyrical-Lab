from flask import render_template, request, redirect, url_for, flash, jsonify
from flask import Blueprint, render_template
from models import Users, Lyrics, StateFold
from flask_login import login_required, current_user
import pronouncing 
import pyphen
import logging
import datetime
import re
from .lyrics_n_summarization import OpenRouterClient
logging.basicConfig(level=logging.DEBUG)

#number of songs displayed per page (display songs route)
PER_PAGE = 3

#syllable counter class

dic = pyphen.Pyphen(lang='en')

class SyllableCounter:

    def __init__(self):
        pass
    
    def count_syllables_in_text(self, lst):
        """takes a list with lines, for each line count the syllables."""
        for line in lst:
            syllable_counts_per_line = [self.line_splitter(line) for line in lst]
            return syllable_counts_per_line
        

    def line_splitter(self, line):
        """Split a line into words and count syllables for each word. Return a list with line and number of syllbles in a line"""
        words = line.split()
        syllable_counts = [self.count_syllables(word) for word in words]
        syllable_sum = sum(syllable_counts)
        line = [line, syllable_sum]
        return line

    @staticmethod
    def count_syllables(word):
        """Count the number of syllables in a word using the pronouncing library.
        If the word is not found in the pronouncing dictionary, use pyphen as a fallback.
        """
        counter = 0

        phones = pronouncing.phones_for_word(word.lower())
        if phones:
            # Get the first pronunciation and count the syllables
            syllable_count = pronouncing.syllable_count(phones[0])
            counter += syllable_count
            return counter
        else:
            # Fallback to pyphen if the word is not found in pronouncing
            hyphenated = dic.inserted(word)
            return max(1, hyphenated.count('-') + 1)  # Ensure at least 1 syllable

home = Blueprint('home', __name__, template_folder="templates", static_folder='static', static_url_path='/')

@home.route('/')
@home.route('/Home')
def index():
    return render_template('index.html')

@home.route('/word search')
def word_search():
    return render_template('word_search.html')

@home.route('/display songs')
@login_required
def songs():
    # from app import db
    # StateFold.query.filter_by(user_id=current_user.uid).delete()
    # db.session.commit()
    page = request.args.get('page', 1, type=int)
    logging.debug(page)
    base_query = Lyrics.query.filter_by(user_id=current_user.uid).order_by(Lyrics.date_created.desc())
    pagination = base_query.paginate(page=page, per_page=PER_PAGE, error_out=False)
    user_lyrics = pagination.items

    for songs in user_lyrics:
        songs.song_lyrics = re.sub(r'\r?\n', '<br>', songs.song_lyrics)

    genres = list(set(lyric.song_genre for lyric in Lyrics.query.filter_by(user_id=current_user.uid).all()))
    moods = list(set(lyric.song_mood for lyric in Lyrics.query.filter_by(user_id=current_user.uid).all()))
    albums = list(set(lyric.song_album for lyric in Lyrics.query.filter_by(user_id=current_user.uid).all() if lyric.song_album))

    new_date = []
    for dt in list(set(lyric.date_created for lyric in Lyrics.query.filter_by(user_id=current_user.uid).all() if lyric.date_created)):
        new_date.append(dt.strftime("%d %B %Y"))

    return render_template(
                            'songs.html', 
                             user_lyrics=user_lyrics,
                             genres=genres,
                             new_date=new_date,
                             moods=moods,
                             albums=albums,
                             page=page,
                             total_pages=pagination.pages
                    )
    
    # logging.debug(current_user.uid)
    # user_lyrics = Lyrics.query.filter_by(user_id=current_user.uid).all()

    # for lyric in user_lyrics:
    #     logging.debug(
    #         f'Song: {lyric.song_name}, Artist: {lyric.song_artist}, Genre: {lyric.song_genre}, Mood: {lyric.song_mood}')
    #     # logging.debug(f'Song lyrics: {lyric.song_lyrics}')

    # for songs in user_lyrics:
    #     songs.song_lyrics = re.sub(r'\r?\n', '<br>', songs.song_lyrics)

    # genres = [lyric.song_genre for lyric in user_lyrics]
    # moods = [lyric.song_mood for lyric in user_lyrics]
    # date = [lyric.date_created for lyric in user_lyrics]
    # albums =  [lyric.song_album for lyric in user_lyrics if lyric.song_album != None]

    # genres = list(set(genres))
    # moods = list(set(moods))
    # albums = list(set(albums))
    # # date = list(set(date))

    

    # new_date = []
    # for dt in list(set(date)):
    #     dt = dt.strftime("%d %B %Y")
    #     new_date.append(dt)

    # logging.debug(moods)
    # logging.debug(new_date)
    # return render_template('songs.html', user_lyrics=user_lyrics, genres=genres, new_date=new_date, moods=moods, albums=albums)

@home.route('/lyrical lab')
@login_required
def lyrical_lab():


    song_id = request.args.get('song_id')
    song = None
    if song_id:
        song = Lyrics.query.filter_by(song_id=song_id, user_id=current_user.uid).first()
        logging.debug("There is a song id")
        return render_template('lyrical_lab.html', song_id=song.song_id)
    else:
        #remove previous drafts
        # from app import db
        # StateFold.query.filter_by(user_id=current_user.uid).delete()
        # db.session.commit()
        return render_template('lyrical_lab.html')

@home.route('/count-syllables', methods=['POST'])
def syllable_count():
    
    data = request.get_json()
    # logging.debug(f'the data is: {list(data)}') 
    syllable_counter = SyllableCounter()
    result = syllable_counter.count_syllables_in_text(data)
    return result
        
@home.route('/save-lyrics', methods=['POST'])
@login_required
def save_lyrics():
    data = request.get_json()
    # Check for required fields
    required = ['song-name', 'genre', 'lyrics', 'artist']
    if not all(data.get(field) for field in required):
        return jsonify({"error": "Missing required fields"}), 400

    # Build kwargs for Lyrics
    lyrics_kwargs = {
        "song_name": data.get('song-name'),
        "song_genre": data.get('genre'),
        "song_lyrics": data.get('lyrics'),
        "user_id": current_user.uid,
        "song_artist": data.get('artist')
    }
    if data.get('mood'):
        lyrics_kwargs["song_mood"] = data.get('mood')
    if data.get('album'):
        lyrics_kwargs["song_album"] = data.get('album')
    
    if Lyrics.query.filter_by(**lyrics_kwargs):
        logging.debug('song already exists')

    new_lyrics = Lyrics(**lyrics_kwargs)

    from app import db
    db.session.add(new_lyrics)
    db.session.commit()
    flash("Lyrics saved successfully!", "success")
    return jsonify({"message": "Lyrics saved successfully!"}), 200

@home.route('/filter', methods=['POST', 'GET'])
@login_required
def filter():
    # data = request.get_json() or {}
    # page = int(data.get('page', 1))
    # genre = data.get("genre")
    # mood = data.get("mood")
    # date = data.get("date")
    # album = data.get("album")

    # filters = [Lyrics.user_id == current_user.uid]
    # logging.debug(filters)
    # if genre: filters.append(Lyrics.song_genre == genre)
    # if mood: filters.append(Lyrics.song_mood == mood)
    # if album: filters.append(Lyrics.song_album == album)
    # if date:
    #     try:
    #         date_formatted = datetime.datetime.strptime(date, "%d %B %Y").date()
    #         filters.append(Lyrics.date_created == date_formatted)
    #     except Exception as e:
    #         logging.error(f'date parsing error: {e}')
    # # date = []
    # # for dt in list(set(lyric.date_created for lyric in Lyrics.query.filter_by(user_id=current_user.uid).all() if lyric.date_created)):
    # #     date.append(dt.strftime("%d %B %Y"))
    
    # base_query = Lyrics.query.filter(*filters).order_by(Lyrics.date_created.desc())
    # pagination = base_query.paginate(page=page, per_page=PER_PAGE, error_out=False)
    # user_lyrics = pagination.items

    # for song in user_lyrics:
    #     song.song_lyrics = re.sub(r'\r?\n', '<br>', song.song_lyrics)
    
    # genres = list(set(lyric.song_genre for lyric in user_lyrics if lyric. song_genre))
    # moods = list(set(lyric.song_mood for lyric in user_lyrics if lyric.song_mood))
    # albums = list(set(getattr(lyric, "song_album", None) for lyric in user_lyrics if getattr(lyric, "song_album", None)))
    # dates = [lyric.date_created for lyric in user_lyrics if lyric.date_created]
    
    # return render_template(
    #     user_lyrics=user_lyrics,
    #     genres=genres,
    #     moods=moods,
    #     albums=albums,
    #     date=dates,
    #     page=page,
    #     total_pages=pagination.pages
    # )
    data = request.get_json() or {}
    if not data:
        return render_template('songs_list_partial.html', user_lyrics=[], genres=[], moods=[], date=[], albums=[])

    genre = data.get("genre")
    mood = data.get("mood")
    date = data.get("date")
    album = data.get("album")
    # read page from JSON payload (fallback to 1)
    try:
        page = int(data.get('page', 1))
    except (TypeError, ValueError):
        page = 1

    logging.debug(genre)
    logging.debug(mood)
    logging.debug(date)
    logging.debug(album)

    filters = [Lyrics.user_id == current_user.uid]  # Always filter by current user

    if genre:
        filters.append(Lyrics.song_genre == genre)
    if mood:
        filters.append(Lyrics.song_mood == mood)
    if album:
        filters.append(Lyrics.song_album == album)
    if date:
        try:
            date_formatted = datetime.datetime.strptime(date, "%d %B %Y").date()
            filters.append(Lyrics.date_created == date_formatted)
        except Exception as e:
            logging.error(f"Date parsing error: {e}")

    base_query = Lyrics.query.filter(*filters).order_by(Lyrics.date_created.desc())
    pagination = base_query.paginate(page=page, per_page=PER_PAGE, error_out=False)
    user_lyrics = pagination.items

    # Replace newlines with <br> for HTML display
    for song in user_lyrics:
        song.song_lyrics = re.sub(r'\r?\n', '<br>', song.song_lyrics)

    genres = list(set(lyric.song_genre for lyric in user_lyrics if lyric.song_genre))
    moods = list(set(lyric.song_mood for lyric in user_lyrics if lyric.song_mood))
    albums = list(set(getattr(lyric, "song_album", None) for lyric in user_lyrics if getattr(lyric, "song_album", None)))
    dates = [lyric.date_created for lyric in user_lyrics if lyric.date_created]
    
    for song in user_lyrics:
        logging.debug(song)

    return render_template(
        'songs_list_partial.html',
        user_lyrics=user_lyrics,
        genres=genres,
        moods=moods,
        albums=albums,
        date=dates,
        page=page,
        total_pages=pagination.pages
    )


# from app import db

@home.route('/statefold', methods=['GET','POST'])
@login_required
def save_state():
    if request.method == 'POST':
        #remove previous drafts
        from app import db
        # StateFold.query.filter_by(user_id=current_user.uid).delete()
        # db.session.commit()

        data = request.get_json()
        statefold_data = {}

        # Collect fields
        if data.get("song_lyrics"): statefold_data["song_lyrics"] = data["song_lyrics"]
        if data.get("song_name"): statefold_data["song_name"] = data["song_name"]
        if data.get("song_artist"): statefold_data["song_artist"] = data["song_artist"]
        if data.get("song_genre"): statefold_data["song_genre"] = data["song_genre"]
        if data.get("song_mood"): statefold_data["song_mood"] = data["song_mood"]
        if data.get("song_album"): statefold_data["song_album"] = data["song_album"]

        # logging.debug(f'the song is {data["song_lyrics"]}')
        # Add user_id to filter by user
        statefold_data["user_id"] = current_user.uid

        # Try to find an existing draft for this user and song name (adjust as needed)
        draft = StateFold.query.filter_by(
            user_id=current_user.uid,
            song_name=statefold_data.get("song_name")
        ).first()

        if draft:
            db.session.delete(draft)
            db.session.commit()

            new_state = StateFold(**statefold_data)
            db.session.add(new_state)
            db.session.commit()
        else:
            new_state = StateFold(**statefold_data)
            db.session.add(new_state)
            db.session.commit()

        return "", 200
    if request.method == 'GET':

        previous_song = StateFold.query.filter_by(user_id=current_user.uid).first()
        if previous_song:
            data = {}
            if previous_song.song_name: data['song_name'] = previous_song.song_name
            if previous_song.song_lyrics: data['song_lyrics'] = previous_song.song_lyrics
            if previous_song.song_genre: data['song_genre'] = previous_song.song_genre
            if previous_song.song_artist: data['song_artist'] = previous_song.song_artist
            if previous_song.song_mood: data['song_mood'] = previous_song.song_mood
            if previous_song.song_album: data['song_album'] = previous_song.song_album

            # logging.debug(data["song_lyrics"])
            #remove previous drafts
            # from app import db
            # StateFold.query.filter_by(user_id=current_user.uid).delete()
            # db.session.commit()
            return jsonify(data), 200
        return "", 404
    
@home.route('/generate-lyrics', methods=['POST'])
@login_required
def gen_lyrics():
    
    data = request.get_json()
    genre = data['genre']
    lyric = data['lyric']

    ai = OpenRouterClient()
    data = {}
    data['lyrics'] = ai.generate_lyrics(lyric, genre)

    if data:
        return jsonify(data), 200 
    return jsonify({"error": "generation failed"}), 404


@home.route('/lyrics-critique',  methods=['POST'])
@login_required
def lyrics_critique():
   
    data = request.get_json()
    lyrics = data['lyrics']
    ai = OpenRouterClient()

    data = {}
    data['critique']  = ai.critique_lyrics(lyrics)
    # data['critique'] =""""""
    logging.debug(data)
    if data:
        return jsonify(data), 200
    return jsonify({"error": "Critique process failed"})


@home.route('/edit-song', methods=['POST'])
@login_required
def edit_song():
    data = request.get_json() or {}
    statefold_data = {}

    # map incoming fields
    for key in ("song_name", "song_lyrics", "song_genre", "song_artist", "song_mood", "song_album"):
        if data.get(key):
            statefold_data[key] = data[key]

    statefold_data["user_id"] = current_user.uid

    # prefer explicit song_id from client if provided
    song = None
    song_id = data.get("song_id")
    if song_id:
        song = Lyrics.query.filter_by(song_id=song_id, user_id=current_user.uid).first()
        logging.debug(f'the song id is {song_id}')
    else:
        print("there is no song id")
        name = statefold_data.get("song_name")
        genre = statefold_data.get("song_genre")
        if name:
            print(name)
            song = Lyrics.query.filter_by(song_name=name, song_genre=genre,user_id=current_user.uid).first()
            # song = Lyrics.query.filter_by(**statefold_data).first()
            print(song)

    # ensure only one draft per user: delete any existing drafts for this user
    from app import db
    StateFold.query.filter_by(user_id=current_user.uid).delete()
    db.session.commit()

    # create new draft from incoming data
    draft = StateFold(**statefold_data)
    db.session.add(draft)
    db.session.commit()

    # return redirect; include song_id if we found a song to edit
    if song:
        logging.debug('song exist in lyrics table')
        return jsonify({"redirect": url_for('home.lyrical_lab', song_id=song.song_id)}), 200

    
    logging.debug('song does not exist in lyrics table')
    return jsonify({"redirect": url_for('home.lyrical_lab')}), 200


@home.route('/update-song', methods=['POST'])
@login_required
def update_song():
    data = request.get_json() or {}
    song_id = data.get("song_id")
    if not song_id:
        return jsonify({"error": "Missing song_id"}), 400

    # find the song belonging to the current user
    song = Lyrics.query.filter_by(song_id=song_id, user_id=current_user.uid).first()
    if not song:
        return jsonify({"error": "Song not found"}), 404

    # update only fields provided
    if "song_name" in data:
        song.song_name = data.get("song_name")
    if "song_lyrics" in data:
        song.song_lyrics = data.get("song_lyrics")
    if "song_artist" in data:
        song.song_artist = data.get("song_artist")
    if "song_genre" in data:
        song.song_genre = data.get("song_genre")
    if "song_mood" in data:
        song.song_mood = data.get("song_mood")
    if "song_album" in data:
        song.song_album = data.get("song_album")

    # update modified date (model uses Date)
    song.date_modified = datetime.date.today()

    # from app import db
    # db.session.commit()
    # logging.debug(f"Updated song {song.song_id} for user {current_user.uid}")
    return jsonify({"message": "Song updated", "song_id": song.song_name}), 200


@home.route('/delete-song', methods=['POST'])
@login_required
def delete_song():

    data = request.get_json()

    logging.debug(data['song_id']) 
    song_id = int(data['song_id'])
    # song = Lyrics.query.filter_by(user_id=current_user.uid, song_id=data['song_id']).first()
    from app import db
    Lyrics.query.filter_by(song_id=song_id, user_id=current_user.uid).delete()
    db.session.commit()

    return jsonify({"message": "Song deleted"}), 200


