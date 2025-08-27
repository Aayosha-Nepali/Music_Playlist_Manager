from collections import deque

class PlaybackManager:
    def __init__(self):
        self.play_queue = deque()   # FIFO Queue
        self.history_stack = []     # LIFO Stack

    def enqueue_song(self, song):
        self.play_queue.append(song)
        print(f"Added '{song[0]}' to play queue.")

    def enqueue_song_from_library(self, library):
        name = input("Song name: ")
        for song in library.songs:
            if song[0].lower() == name.lower():  # match by song title
                self.enqueue_song(song)
                return
        print("Song not found.")

    def play_next(self):
        if not self.play_queue:
            print("Play queue is empty.")
            return
        song = self.play_queue.popleft()
        self.history_stack.append(song)
        print(f"Playing: {song[0]} by {song[1]}")

    def show_history(self):
        if not self.history_stack:
            print("No history.")
            return
        print("\n--- Listening History ---")
        for song in reversed(self.history_stack):
            print(f"{song[0]} by {song[1]}")
