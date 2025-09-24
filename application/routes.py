from flask import render_template, request, redirect, url_for, flash, jsonify
from flask import Blueprint, render_template
from models import Users, Lyrics
from flask_login import login_required, current_user
import pronouncing 
import pyphen
import logging
logging.basicConfig(level=logging.DEBUG)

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
def songs():
    return render_template('songs.html')

@home.route('/lyrical lab')
@login_required
def lyrical_lab():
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
    logging.debug(f'the data received is: {data}')
    new_lyrics = Lyrics(
        song_name=data.get('song-name'),
        song_genre=data.get('genre'),
        song_lyrics=data.get('lyrics'),
        user_id=current_user.uid,
        song_artist=data.get('artist'),
        song_mood=data.get('mood')
    )

    from app import db
    db.session.add(new_lyrics)
    db.session.commit()
    flash("Lyrics saved successfully!", "success")
    return jsonify({"message": "Lyrics saved successfully!"}), 200