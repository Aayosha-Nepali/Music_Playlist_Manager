# Week 4: Linked List
class Node:
    def __init__(self, data):
        self.data = data  # data is [title, artist]
        self.next = None

class Playlist:
    def __init__(self):
        self.head = None
        self.songs = []

    def append(self, song):
        new_node = Node(song)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.songs.append(song)

    def build_from_library(self, songs):
        self.head, self.songs = None, []
        for s in songs:
            self.append(s)
        print("Playlist built from library.")

    def display(self):
        if not self.head:
            print("Playlist is empty.")
            return
        print("\n--- Playlist ---")
        current = self.head
        pos = 1
        while current:
            s = current.data
            print(f"{pos}. {s[0]} - {s[1]}")
            current = current.next
            pos += 1

    def insert(self, song, pos):
        new_node = Node(song)
        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            self.songs.insert(0, song)
            return
        current = self.head
        for _ in range(pos - 2):
            if not current.next:
                break
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self.songs.insert(pos - 1, song)

    def insert_song_interactive(self):
        name = input("Song name: ")
        artist = input("Artist: ")
        try:
            pos = int(input("Add at position: "))
            song = [name, artist]
            self.insert(song, pos)
            print(f"Inserted '{name}' at position {pos}.")
        except ValueError:
            print("Invalid input.")

    def delete(self, name):
        if not self.head:
            print("Playlist empty.")
            return
        if self.head.data[0].lower() == name.lower():
            self.head = self.head.next
            return
        current = self.head
        while current.next and current.next.data[0].lower() != name.lower():
            current = current.next
        if current.next:
            current.next = current.next.next
        else:
            print("Song not found.")

    def delete_song_interactive(self):
        name = input("Song to delete: ")
        self.delete(name)
        print(f"Deleted '{name}' if it was available.")
