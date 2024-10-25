from datetime import date
import sqlite3

DB_FILE = 'entries.db'  # File for storing the SQLite database

def get_db_connection():
    """
    Creates a new SQLite database connection for each request.
    Ensures the connection is not shared across threads.
    """
    return sqlite3.connect(DB_FILE)

class model:
    def __init__(self):
        """
        Initializes the database connection and ensures the required 'songs' table
        is created if it does not already exist.
        """
        connection = get_db_connection()  # Get a new connection for setup
        cursor = connection.cursor()

        # Create the songs table
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS songs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                artist TEXT,
                genre TEXT,
                release_date TEXT,
                lyrics TEXT,
                rating REAL
            )"""
        )
        connection.commit()
        cursor.close()
        connection.close()

    def add_song(self, title, artist, genre, release_date, lyrics, rating):
        """
        Adds a new song to the 'songs' table.

        :param title: Title of the song.
        :param artist: Artist of the song.
        :param genre: Genre of the song.
        :param release_date: Release date of the song.
        :param lyrics: Lyrics of the song.
        :param rating: Rating of the song (can be a float or integer).
        """
        connection = get_db_connection()  # Get a new connection for this operation
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO songs (title, artist, genre, release_date, lyrics, rating) VALUES (?, ?, ?, ?, ?, ?)",
            (title, artist, genre, release_date, lyrics, rating)
        )
        connection.commit()
        cursor.close()
        connection.close()

    def get_all_songs(self):
        """
        Retrieves all songs from the 'songs' table.

        :return: A list of tuples, where each tuple contains the song title, artist name, genre name,
                 release date, lyrics, and rating.
        """
        connection = get_db_connection()  # Get a new connection for this operation
        cursor = connection.cursor()
        cursor.execute(
            "SELECT title, artist, genre, release_date, lyrics, rating FROM songs"
        )
        songs = cursor.fetchall()
        cursor.close()
        connection.close()
        return songs

    def close(self):
        """
        Closes the database connection. 
        In this version, each operation gets its own connection, so no persistent connection to close.
        """
        pass  # No need to explicitly close in this case since each method handles connection close
