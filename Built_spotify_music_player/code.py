import random


class Song:

    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration

    def display_info(self):
        print(
            f"Song: {self.title} | "
            f"Artist: {self.artist} | "
            f"Duration: {self.duration} seconds"
        )


class Playlist:

    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)
        print(f"{song.title} added to playlist {self.name}")

    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"{song.title} removed from playlist")

    def display_songs(self):
        print(f"\nPlaylist: {self.name}")

        for song in self.songs:
            song.display_info()


class AudioOutputDevice:

    def connect(self):
        raise NotImplementedError

    def disconnect(self):
        raise NotImplementedError


class Headphones(AudioOutputDevice):

    def connect(self):
        print("Headphones connected successfully")

    def disconnect(self):
        print("Headphones disconnected")


class Speakers(AudioOutputDevice):

    def connect(self):
        print("Speakers connected successfully")

    def disconnect(self):
        print("Speakers disconnected")


class BluetoothSpeaker(AudioOutputDevice):

    def connect(self):
        print("Bluetooth speaker connected successfully")

    def disconnect(self):
        print("Bluetooth speaker disconnected")


class DeviceFactory:

    @staticmethod
    def create_device(device_type):

        if device_type == "headphones":
            return Headphones()

        elif device_type == "speakers":
            return Speakers()

        elif device_type == "bluetooth":
            return BluetoothSpeaker()

        else:
            raise ValueError("Invalid device type")


class DeviceManager:

    _instance = None

    @classmethod
    def get_instance(cls):

        if cls._instance is None:
            cls._instance = cls()

        return cls._instance

    def __init__(self):

        if self.__class__._instance is not None:
            raise RuntimeError("Use get_instance()")

        self.connected_device = None

    def connect_device(self, device):

        if self.connected_device is not None:
            self.connected_device.disconnect()

        self.connected_device = device
        self.connected_device.connect()

    def disconnect_device(self):

        if self.connected_device is not None:
            self.connected_device.disconnect()
            self.connected_device = None

        else:
            print("No device is currently connected")


class AudioEngine:

    def __init__(self):
        self.current_song = None
        self.is_playing = False
        self.output_device = None

    def set_output_device(self, device):
        self.output_device = device

    def play_song(self, song):

        self.current_song = song
        self.is_playing = True

        print("\n------------------------------")
        print("NOW PLAYING")
        print("Song:", song.title)
        print("Artist:", song.artist)

        if self.output_device is not None:
            print("Output device:", type(self.output_device).__name__)

        print("------------------------------")

    def pause(self):

        if self.is_playing:
            self.is_playing = False
            print("\nMusic paused")

        else:
            print("\nNo music is currently playing")

    def resume(self):

        if self.current_song is not None and not self.is_playing:
            self.is_playing = True
            print("\nResuming:", self.current_song.title)

        else:
            print("\nNothing to resume")

    def stop(self):

        if self.current_song is not None:
            print("\nStopped:", self.current_song.title)

        self.is_playing = False
        self.current_song = None


class PlaybackStrategy:

    def play(self, songs, audio_engine):
        raise NotImplementedError


class SequentialStrategy(PlaybackStrategy):

    def play(self, songs, audio_engine):

        print("\nPlayback Mode: Sequential")

        for song in songs:
            audio_engine.play_song(song)


class RandomStrategy(PlaybackStrategy):

    def play(self, songs, audio_engine):

        print("\nPlayback Mode: Random")

        shuffled_songs = songs.copy()
        random.shuffle(shuffled_songs)

        for song in shuffled_songs:
            audio_engine.play_song(song)


class CustomQueueStrategy(PlaybackStrategy):

    def __init__(self, custom_queue):
        self.custom_queue = custom_queue

    def play(self, songs, audio_engine):

        print("\nPlayback Mode: Custom Queue")

        for song in self.custom_queue:

            if song in songs:
                audio_engine.play_song(song)

            else:
                print("Song not found in collection:", song.title)


class StrategyManager:

    def __init__(self):
        self.strategy = None

    def set_strategy(self, strategy):
        self.strategy = strategy
        print("\nStrategy selected:", type(strategy).__name__)

    def get_strategy(self):
        return self.strategy


class LibraryManager:

    def __init__(self):
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)
        print("Song added to library:", song.title)

    def get_songs(self):
        return self.songs

    def get_song(self, title):

        for song in self.songs:

            if song.title.lower() == title.lower():
                return song

        return None


class PlaylistManager:

    def __init__(self):
        self.playlists = []

    def create_playlist(self, name):
        playlist = Playlist(name)
        self.playlists.append(playlist)
        print("\nPlaylist created:", name)
        return playlist

    def get_playlist(self, name):

        for playlist in self.playlists:

            if playlist.name.lower() == name.lower():
                return playlist

        return None

    def add_song_to_playlist(self, playlist_name, song):

        playlist = self.get_playlist(playlist_name)

        if playlist is not None:
            playlist.add_song(song)

        else:
            print("Playlist not found")


class MusicPlayerFacade:

    def __init__(self):
        self.library_manager = LibraryManager()
        self.playlist_manager = PlaylistManager()
        self.device_manager = DeviceManager.get_instance()
        self.strategy_manager = StrategyManager()
        self.audio_engine = AudioEngine()

    def create_song(self, title, artist, duration):
        song = Song(title, artist, duration)
        self.library_manager.add_song(song)
        return song

    def create_playlist(self, name):
        return self.playlist_manager.create_playlist(name)

    def add_song_to_playlist(self, playlist_name, song):
        self.playlist_manager.add_song_to_playlist(playlist_name, song)

    def connect_device(self, device_type):
        device = DeviceFactory.create_device(device_type)
        self.device_manager.connect_device(device)
        self.audio_engine.set_output_device(device)

    def disconnect_device(self):
        self.device_manager.disconnect_device()
        self.audio_engine.set_output_device(None)

    def set_playback_strategy(self, mode, custom_queue=None):

        if mode == "sequential":
            strategy = SequentialStrategy()

        elif mode == "random":
            strategy = RandomStrategy()

        elif mode == "custom":
            strategy = CustomQueueStrategy(
                custom_queue if custom_queue is not None else []
            )

        else:
            raise ValueError("Invalid playback strategy")

        self.strategy_manager.set_strategy(strategy)

    def play(self, playlist_name=None):

        if playlist_name is None:
            songs = self.library_manager.get_songs()

        else:
            playlist = self.playlist_manager.get_playlist(playlist_name)

            if playlist is None:
                print("Playlist not found")
                return

            songs = playlist.songs

        strategy = self.strategy_manager.get_strategy()

        if strategy is None:
            print("Please select a playback strategy first")
            return

        if not songs:
            print("No songs available to play")
            return

        strategy.play(songs, self.audio_engine)

    def pause(self):
        self.audio_engine.pause()

    def resume(self):
        self.audio_engine.resume()

    def stop(self):
        self.audio_engine.stop()


class MusicPlayerApplication:

    _instance = None

    def __init__(self):

        if self.__class__._instance is not None:
            raise RuntimeError("Use get_instance()")

        self.player = MusicPlayerFacade()

    @classmethod
    def get_instance(cls):

        if cls._instance is None:
            cls._instance = cls()

        return cls._instance


def main():

    application = MusicPlayerApplication.get_instance()
    player = application.player

    print("\n========== MUSIC PLAYER ==========")

    song1 = player.create_song("Kesariya", "Arijit Singh", 240)
    song2 = player.create_song("Tum Hi Ho", "Arijit Singh", 260)
    song3 = player.create_song("Perfect", "Ed Sheeran", 250)
    song4 = player.create_song("Believer", "Imagine Dragons", 210)

    player.create_playlist("My Favorites")

    player.add_song_to_playlist("My Favorites", song1)
    player.add_song_to_playlist("My Favorites", song2)
    player.add_song_to_playlist("My Favorites", song3)

    player.connect_device("headphones")

    player.set_playback_strategy("sequential")
    player.play("My Favorites")

    player.pause()
    player.resume()

    player.set_playback_strategy("random")
    player.play()

    custom_queue = [song4, song1, song3]
    player.set_playback_strategy("custom", custom_queue)
    player.play()

    player.stop()
    player.disconnect_device()

    print("\n========== APPLICATION FINISHED ==========")


if __name__ == "__main__":
    main()
