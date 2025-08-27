import random
from collections import deque
import heapq

class SongNode:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
        self.next = None
        self.prev = None

class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_song(self, title, artist):
        new_node = SongNode(title, artist)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    def remove_song(self, title):
        current = self.head
        while current:
            if current.title == title:
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev
                return True
            current = current.next
        return False

    def display(self):
        current = self.head
        songs = []
        while current:
            songs.append(f"{current.title} - {current.artist}")
            current = current.next
        return songs

    def to_list(self):
        lst = []
        current = self.head
        while current:
            lst.append((current.title, current.artist))
            current = current.next
        return lst

class MusicManager:
    def __init__(self):
        self.song_library = [] 
        self.playlist = Playlist()
        self.history = []  
        self.play_next = deque()  
        self.party_mode = []  
    
    # Adding song to library
    def add_to_library(self, title, artist):
        self.song_library.append((title, artist))
    
    # Displays songs filtered by artist
    def filter_songs_by_artist(self, artist):
        return [f"{title} - {art}" for title, art in self.song_library if art.lower() == artist.lower()]
    
    def recursive_shuffle(self, songs):
        if len(songs) <= 1:
            return songs
        index = random.randint(0, len(songs)-1)
        chosen = songs.pop(index)
        return [chosen] + self.recursive_shuffle(songs)
    
    # Add song to playlist
    def add_to_playlist(self, title, artist):
        self.playlist.add_song(title, artist)
    
    # Removes song from playlist
    def remove_from_playlist(self, title):
        return self.playlist.remove_song(title)
    
    # Play song (update history)
    def play_song(self, title, artist):
        print(f"Playing: {title} - {artist}")
        self.history.append((title, artist))
    
    # Play next song
    def play_next_song(self):
        if self.play_next:
            song = self.play_next.popleft()
            self.play_song(*song)
        else:
            print("Play-next queue is empty.")
    
    # Party mode: add song with priority
    def add_to_party_mode(self, title, artist, priority):
        # use negative priority because heapq is min-heap
        heapq.heappush(self.party_mode, (-priority, (title, artist)))
    
    def play_party_song(self):
        if self.party_mode:
            _, song = heapq.heappop(self.party_mode)
            self.play_song(*song)
        else:
            print("Party mode queue is empty.")
    
    # Show history
    def show_history(self):
        return list(reversed(self.history))


def main_menu():
    manager = MusicManager()
    # Sample library with real songs
    manager.add_to_library("Blinding Lights", "The Weeknd")
    manager.add_to_library("People", "Libianca")
    manager.add_to_library("Mama Said", "Lukas Graham")
    manager.add_to_library("Shape of You", "Ed Sheeran")
    manager.add_to_library("Levitating", "Dua Lipa")
    manager.add_to_library("Save Your Tears", "The Weeknd")
    manager.add_to_library("Peaches", "Justin Bieber")
    manager.add_to_library("Watermelon Sugar", "Harry Styles")
    manager.add_to_library("Bad Habits", "Ed Sheeran")
    manager.add_to_library("Good 4 U", "Olivia Rodrigo")
    manager.add_to_library("Blow Me", "Pink")
    manager.add_to_library("Just Give Me A Reason", "Pink")
    manager.add_to_library("Drivers License", "Olivia Rodrigo")


    while True:
        print("\n=== Music Playlist Manager ===")
        print("1. View Library")
        print("2. Filter by Artist")
        print("3. Add Song to Playlist")
        print("4. Remove Song from Playlist")
        print("5. View Playlist")
        print("6. Shuffle Playlist")
        print("7. Play Song")
        print("8. Add to Play Next Queue")
        print("9. Play Next Song")
        print("10. Add to Party Mode")
        print("11. Play Party Song")
        print("12. Show History")
        print("13. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            for t, a in manager.song_library:
                print(f"{t} - {a}")
        elif choice == '2':
            artist = input("Enter artist name: ")
            filtered = manager.filter_songs_by_artist(artist)
            if filtered:
                print("Filtered Songs:")
                for song in filtered:
                    print(song)
            else:
                print("No songs found for this artist.")
        elif choice == '3':
            title = input("Enter song title: ")
            artist = input("Enter artist: ")
            manager.add_to_playlist(title, artist)
            print("Song added to playlist.")
        elif choice == '4':
            title = input("Enter song title to remove: ")
            if manager.remove_from_playlist(title):
                print("Song removed from playlist.")
            else:
                print("Song not found in playlist.")
        elif choice == '5':
            playlist_songs = manager.playlist.display()
            if playlist_songs:
                print("Playlist:")
                for song in playlist_songs:
                    print(song)
            else:
                print("Playlist is empty.")
        elif choice == '6':
            songs = manager.playlist.to_list()
            shuffled = manager.recursive_shuffle(songs)
            print("Shuffled Playlist:")
            for t, a in shuffled:
                print(f"{t} - {a}")
        elif choice == '7':
            title = input("Enter song title to play: ")
            artist = input("Enter artist: ")
            manager.play_song(title, artist)
        elif choice == '8':
            title = input("Enter song title: ")
            artist = input("Enter artist: ")
            manager.play_next.append((title, artist))
            print("Song added to play next queue.")
        elif choice == '9':
            manager.play_next_song()
        elif choice == '10':
            title = input("Enter song title: ")
            artist = input("Enter artist: ")
            priority = int(input("Enter priority (higher number = higher priority): "))
            manager.add_to_party_mode(title, artist, priority)
            print("Song added to party mode.")
        elif choice == '11':
            manager.play_party_song()
        elif choice == '12':
            history = manager.show_history()
            print("Listening History:")
            for t, a in history:
                print(f"{t} - {a}")
        elif choice == '13':
            print("Exiting Music Playlist Manager. Thank you for using me")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()
