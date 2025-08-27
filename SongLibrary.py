class SongLibrary:
    def __init__(self):
        # Week 1: List of songs [title, artist]
        self.songs = [
            ["Glue Song", "Beabadoobee"],
            ["Cake by the Ocean", "DNCE"],
            ["I tried", "Daniel Seavey"],
            ["Honey, I'm Good", "Andy Grammer"],
            ["Crush", "Polyphia"],
            ["You Belong With Me", "Taylor Swift"],
            ["Yellow", "Coldplay"],
            ["Nights Like This", "The Kid LAROI"],
            ["27", "MGK"],
            ["Wishing Well", "Juice WRLD"]
        ]

    def display_songs(self):
        if not self.songs:
            print("Song library is empty.")
            return
        print("\n--- Song Library ---")
        for idx, song in enumerate(self.songs, start=1):
            print(f"{idx}. {song[0]} - {song[1]}")

    def filter_by_artist(self, artist):
        filtered = [s for s in self.songs if s[1].lower() == artist.lower()]
        if not filtered:
            print(f"No songs found by {artist}.")
            return
        print(f"\nSongs by {artist}:")
        for s in filtered:
            print(f"- {s[0]}")

    def add_song(self, name, artist):
        for song in self.songs:
            if song[0].lower() == name.lower() and song[1].lower() == artist.lower():
                print("Song already exists.")
                return
        self.songs.append([name, artist])
        print(f"Added '{name}' by {artist}.")

    def add_song_interactive(self):
        name = input("Song name: ")
        artist = input("Artist: ")
        self.add_song(name, artist)
