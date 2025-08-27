import random

# Week 2: Recursion
def shuffle_playlist_recursive(songs):
    if len(songs) <= 1:
        return songs
    mid = random.randint(0, len(songs) - 1)
    left = shuffle_playlist_recursive(songs[:mid])
    right = shuffle_playlist_recursive(songs[mid+1:])
    return left + [songs[mid]] + right
