from SongLibrary import SongLibrary
from Playlist import Playlist
from Shuffle import shuffle_playlist_recursive
from Playback import PlaybackManager

def menu_loop():
    library = SongLibrary()
    playlist = Playlist()
    playback = PlaybackManager()

    while True:
        print("\n~~~~~~ Music Playlist Manager ~~~~~~")
        print("1. Add Song to Library")
        print("2. View Song Library")
        print("3. Filter Songs by Artist")
        print("4. Create Playlist from Library")
        print("5. View Playlist")
        print("6. Shuffle Playlist")
        print("7. Add Song to Playlist")
        print("8. Remove Song from Playlist")
        print("9. Add Song to Play Queue")
        print("10. Play Next Song")
        print("11. Show Listening History")
        print("12. Exit")


        choice = input("\nSelect from 1 - 12: ")

        if choice == '1':
            library.add_song_interactive()
        elif choice == '2':
            library.display_songs()
        elif choice == '3':
            artist = input("Enter artist name: ")
            library.filter_by_artist(artist)
        elif choice == '4':
            playlist.build_from_library(library.songs)
        elif choice == '5':
            playlist.display()
        elif choice == '6':
            playlist.songs = shuffle_playlist_recursive(playlist.songs)
            print("Playlist shuffled successfully.")
            playlist.build_from_library(playlist.songs)
        elif choice == '7':
            playlist.insert_song_interactive()
        elif choice == '8':
            playlist.delete_song_interactive()
        elif choice == '9':
            playback.enqueue_song_from_library(library)
        elif choice == '10':
            playback.play_next()
        elif choice == '11':
            playback.show_history()
        elif choice == '12':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu_loop()
