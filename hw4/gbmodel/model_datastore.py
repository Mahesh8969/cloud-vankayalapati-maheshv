from google.cloud import datastore

class model:
    def __init__(self):
        """
        Initializes the Datastore client. Ensures compatibility with the existing SQLite model structure.
        """
        self.client = datastore.Client()
        self.kind = "Song"  # Equivalent to the 'songs' table in SQLite

    def add_song(self, title, artist, genre, release_date, lyrics, rating):
        """
        Adds a new song to the 'Song' kind in Google Cloud Datastore.

        :param title: Title of the song.
        :param artist: Artist of the song.
        :param genre: Genre of the song.
        :param release_date: Release date of the song.
        :param lyrics: Lyrics of the song.
        :param rating: Rating of the song (can be a float or integer).
        """
        # Create a new entity for the Song kind
        key = self.client.key(self.kind)
        song = datastore.Entity(key=key)
        
        # Populate the entity with song details
        song.update({
            'title': title,
            'artist': artist,
            'genre': genre,
            'release_date': release_date,  # Stored as a string or formatted date
            'lyrics': lyrics,
            'rating': rating  # Float or integer
        })

        # Save the entity to Datastore
        self.client.put(song)

    def get_all_songs(self):
        """
        Retrieves all songs from the 'Song' kind in Google Cloud Datastore.

        :return: A list of tuples, where each tuple contains the song title, artist name, genre name,
                 release date, lyrics, and rating.
        """
        # Query all Song entities
        query = self.client.query(kind=self.kind)
        results = list(query.fetch())

        # Mimic SQLite's output format: list of tuples
        return [
            (
                song.get('title', ''),
                song.get('artist', ''),
                song.get('genre', ''),
                song.get('release_date', ''),
                song.get('lyrics', ''),
                song.get('rating', 0)  # Default rating is 0 if not set
            )
            for song in results
        ]

    def close(self):
        """
        Closes the database connection.
        For Google Cloud Datastore, explicit close is unnecessary as the client manages connections.
        """
        pass  # No explicit connection to close
