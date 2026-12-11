# Music Player: Low Level Design (Python)

A console music player built to practice **Low Level Design (LLD)** and **design patterns**.
Playback is simulated with `print` statements, so the focus stays on **classes, relationships and patterns**, not audio.

> **Story to remember the whole project:** a **music cafe**.
> Songs are records, a playlist is a box of records, the device is the speaker, managers are staff, and the **Facade is the reception desk**, the only place the customer (`main`) talks to.

---

## Table of Contents

1. [Features](#features)
2. [How to Run](#how-to-run)
3. [Design Patterns Used](#design-patterns-used)
4. [Architecture (Layers)](#architecture-layers)
5. [Class Diagram (UML)](#class-diagram-uml)
6. [Relationships Explained](#relationships-explained)
7. [Class Reference](#class-reference)
8. [Sequence Diagrams](#sequence-diagrams)
9. [AudioEngine State Diagram](#audioengine-state-diagram)
10. [How Data Moves Between Classes](#how-data-moves-between-classes)
11. [Sample Output](#sample-output)
12. [Extending the Project](#extending-the-project)
13. [Known Limitations](#known-limitations)

---

## Features

- Add songs to a library
- Create playlists and add songs to them
- Connect an output device: **headphones, speakers, bluetooth**
- Switch device safely (the old one is disconnected first)
- Three playback modes: **sequential, random, custom queue**
- Play, pause, resume and stop
- Play either the **whole library** or **one playlist**

---

## How to Run

Requires Python 3.8 or newer. No external libraries.

```bash
python music_player_clean.py
```

---

## Design Patterns Used

| Pattern | Where | The problem it solves | Real-life picture |
|---|---|---|---|
| **Factory** | `DeviceFactory` | Creating the right device from a string without `if/else` spread everywhere | Shoe shop: say the size, get the shoe |
| **Singleton** | `DeviceManager`, `MusicPlayerApplication` | Exactly one shared instance for the whole app | One electricity meter per house |
| **Strategy** | `PlaybackStrategy` and 3 subclasses | Several ways to play the same songs, switchable at runtime | Google Maps: fastest, shortest, no tolls |
| **Facade** | `MusicPlayerFacade` | `main()` should not talk to 5 classes separately | Hotel reception desk |

Also followed: **Single Responsibility** (one class, one job) and **Open/Closed** (add new devices or modes by adding classes, not editing old ones).

---

## Architecture (Layers)

```mermaid
flowchart TD
    A[main] --> B[MusicPlayerApplication<br/>Singleton]
    B --> C[MusicPlayerFacade<br/>Facade]

    C --> D[LibraryManager]
    C --> E[PlaylistManager]
    C --> F[DeviceManager<br/>Singleton]
    C --> G[StrategyManager]
    C --> H[AudioEngine]

    D --> I[Song]
    E --> J[Playlist]
    J --> I
    F --> K[AudioOutputDevice]
    G --> L[PlaybackStrategy]
    C -. creates via .-> M[DeviceFactory]
    M -. creates .-> K
```

**Read it top to bottom:** the user only touches the top. Work flows down to the small classes at the bottom.

---

## Class Diagram (UML)

```mermaid
classDiagram
    direction TB

    %% ---------- Model ----------
    class Song {
        +String title
        +String artist
        +int duration
        +display_info()
    }

    class Playlist {
        +String name
        +List~Song~ songs
        +add_song(song)
        +remove_song(song)
        +display_songs()
    }

    %% ---------- Devices (Factory) ----------
    class AudioOutputDevice {
        <<abstract>>
        +connect()
        +disconnect()
    }
    class Headphones {
        +connect()
        +disconnect()
    }
    class Speakers {
        +connect()
        +disconnect()
    }
    class BluetoothSpeaker {
        +connect()
        +disconnect()
    }
    class DeviceFactory {
        +create_device(device_type)$ AudioOutputDevice
    }

    %% ---------- Device Manager (Singleton) ----------
    class DeviceManager {
        -DeviceManager _instance$
        +AudioOutputDevice connected_device
        +get_instance()$ DeviceManager
        +connect_device(device)
        +disconnect_device()
    }

    %% ---------- Engine ----------
    class AudioEngine {
        +Song current_song
        +bool is_playing
        +AudioOutputDevice output_device
        +set_output_device(device)
        +play_song(song)
        +pause()
        +resume()
        +stop()
    }

    %% ---------- Strategy ----------
    class PlaybackStrategy {
        <<abstract>>
        +play(songs, audio_engine)
    }
    class SequentialStrategy {
        +play(songs, audio_engine)
    }
    class RandomStrategy {
        +play(songs, audio_engine)
    }
    class CustomQueueStrategy {
        +List~Song~ custom_queue
        +play(songs, audio_engine)
    }
    class StrategyManager {
        +PlaybackStrategy strategy
        +set_strategy(strategy)
        +get_strategy()
    }

    %% ---------- Managers ----------
    class LibraryManager {
        +List~Song~ songs
        +add_song(song)
        +get_songs()
        +get_song(title)
    }
    class PlaylistManager {
        +List~Playlist~ playlists
        +create_playlist(name)
        +get_playlist(name)
        +add_song_to_playlist(name, song)
    }

    %% ---------- Facade and Application ----------
    class MusicPlayerFacade {
        +create_song(title, artist, duration)
        +create_playlist(name)
        +add_song_to_playlist(name, song)
        +connect_device(device_type)
        +disconnect_device()
        +set_playback_strategy(mode, custom_queue)
        +play(playlist_name)
        +pause()
        +resume()
        +stop()
    }
    class MusicPlayerApplication {
        -MusicPlayerApplication _instance$
        +MusicPlayerFacade player
        +get_instance()$ MusicPlayerApplication
    }

    %% ---------- IS-A (inheritance) ----------
    AudioOutputDevice <|-- Headphones
    AudioOutputDevice <|-- Speakers
    AudioOutputDevice <|-- BluetoothSpeaker
    PlaybackStrategy <|-- SequentialStrategy
    PlaybackStrategy <|-- RandomStrategy
    PlaybackStrategy <|-- CustomQueueStrategy

    %% ---------- HAS-A (aggregation: parts can live without the whole) ----------
    Playlist o-- Song : holds many
    LibraryManager o-- Song : holds many
    CustomQueueStrategy o-- Song : holds many
    PlaylistManager o-- Playlist : holds many

    %% ---------- HAS-A (composition: Facade owns its parts) ----------
    MusicPlayerApplication *-- MusicPlayerFacade
    MusicPlayerFacade *-- LibraryManager
    MusicPlayerFacade *-- PlaylistManager
    MusicPlayerFacade *-- StrategyManager
    MusicPlayerFacade *-- AudioEngine
    MusicPlayerFacade --> DeviceManager : shared singleton

    %% ---------- Holds / USES ----------
    StrategyManager --> PlaybackStrategy : holds current
    DeviceManager --> AudioOutputDevice : connected_device
    AudioEngine --> AudioOutputDevice : output_device
    AudioEngine --> Song : current_song
    PlaybackStrategy ..> AudioEngine : uses
    PlaybackStrategy ..> Song : plays

    %% ---------- CREATES ----------
    DeviceFactory ..> AudioOutputDevice : creates
    PlaylistManager ..> Playlist : creates
    MusicPlayerFacade ..> DeviceFactory : uses
    MusicPlayerFacade ..> Song : creates
```

### How to read the arrows

| Arrow | Name | Meaning | Example |
|---|---|---|---|
| `<\|--` | Inheritance (IS-A) | child is a kind of parent | `Headphones` is an `AudioOutputDevice` |
| `*--` | Composition (HAS-A, owns) | whole creates and owns the part | `Facade` owns `AudioEngine` |
| `o--` | Aggregation (HAS-A, holds) | whole holds parts that can exist alone | `Playlist` holds `Song`s |
| `-->` | Association | keeps a reference to another object | `AudioEngine` keeps `output_device` |
| `..>` | Dependency (USES) | uses it temporarily | `Strategy` uses `AudioEngine` |

---

## Relationships Explained

### 1. IS-A (Inheritance)

```
AudioOutputDevice            PlaybackStrategy
 ├── Headphones               ├── SequentialStrategy
 ├── Speakers                 ├── RandomStrategy
 └── BluetoothSpeaker         └── CustomQueueStrategy
```

**Story:** every phone charger has a USB plug (`connect()`), but a Samsung and an Apple charger work differently inside. The rest of the code only needs the plug shape.

### 2. HAS-A (Aggregation and Composition)

| Owner | Has | Type |
|---|---|---|
| `Playlist` | many `Song` | Aggregation (songs survive if the playlist is deleted) |
| `LibraryManager` | many `Song` | Aggregation |
| `PlaylistManager` | many `Playlist` | Aggregation |
| `MusicPlayerApplication` | one `MusicPlayerFacade` | Composition |
| `MusicPlayerFacade` | `LibraryManager`, `PlaylistManager`, `StrategyManager`, `AudioEngine` | Composition |

**Story:** a school has classrooms (composition: no school, no classrooms). A classroom has students (aggregation: students exist without that classroom).

### 3. CREATES

```
DeviceFactory    ──creates──> Headphones / Speakers / BluetoothSpeaker
PlaylistManager  ──creates──> Playlist
Facade           ──creates──> Song, and picks a Strategy
```

### 4. USES (Collaboration)

```
PlaybackStrategy ──uses──> AudioEngine   (strategy decides ORDER, engine PLAYS)
AudioEngine      ──uses──> Song, AudioOutputDevice
DeviceManager    ──uses──> AudioOutputDevice  (connect / disconnect)
```

**Story:** in a restaurant, the **waiter** (strategy) decides the order of dishes, and the **chef** (AudioEngine) cooks each one. Neither does the other's job.

### 5. ONLY ONE (Singleton)

| Class | Why only one |
|---|---|
| `DeviceManager` | Two managers could disagree about which device is connected |
| `MusicPlayerApplication` | One application, one facade, one shared state |

---

## Class Reference

### Model

| Class | Responsibility | Key data |
|---|---|---|
| `Song` | Holds information about one song | `title`, `artist`, `duration` |
| `Playlist` | A named list of songs | `name`, `songs` |

### Devices (Factory)

| Class | Responsibility |
|---|---|
| `AudioOutputDevice` | The rule sheet: every device must `connect()` and `disconnect()` |
| `Headphones`, `Speakers`, `BluetoothSpeaker` | Concrete devices |
| `DeviceFactory` | Builds the right device from `"headphones"`, `"speakers"` or `"bluetooth"` |
| `DeviceManager` | Singleton. Remembers the connected device and switches safely |

### Playback (Strategy)

| Class | Responsibility |
|---|---|
| `AudioEngine` | Does the actual (simulated) playing, pausing, resuming, stopping |
| `PlaybackStrategy` | The rule sheet: every mode has `play(songs, audio_engine)` |
| `SequentialStrategy` | Plays in original order |
| `RandomStrategy` | Plays a shuffled **copy** so the original list is untouched |
| `CustomQueueStrategy` | Plays the user's own queue, skipping songs not in the collection |
| `StrategyManager` | Remembers which strategy is currently selected |

### Managers and Entry Points

| Class | Responsibility |
|---|---|
| `LibraryManager` | Stores and finds all songs |
| `PlaylistManager` | Creates and finds playlists, adds songs to them |
| `MusicPlayerFacade` | Single doorway that coordinates everything |
| `MusicPlayerApplication` | Singleton holding the one facade |

---

## Sequence Diagrams

### `player.connect_device("headphones")`

```mermaid
sequenceDiagram
    participant Main as main()
    participant F as MusicPlayerFacade
    participant DF as DeviceFactory
    participant DM as DeviceManager
    participant AE as AudioEngine
    participant H as Headphones

    Main->>F: connect_device("headphones")
    F->>DF: create_device("headphones")
    DF-->>F: Headphones object
    F->>DM: connect_device(device)
    opt a device is already connected
        DM->>DM: old_device.disconnect()
    end
    DM->>DM: connected_device = device
    DM->>H: connect()
    H-->>DM: prints connected message
    F->>AE: set_output_device(device)
    Note over DM,AE: Both hold the SAME Headphones object.<br/>Manager controls the connection,<br/>engine uses it for output.
```

### `player.play("My Favorites")`

```mermaid
sequenceDiagram
    participant Main as main()
    participant F as MusicPlayerFacade
    participant PM as PlaylistManager
    participant SM as StrategyManager
    participant S as SequentialStrategy
    participant AE as AudioEngine

    Main->>F: play("My Favorites")
    F->>PM: get_playlist("My Favorites")
    PM-->>F: playlist
    F->>SM: get_strategy()
    SM-->>F: SequentialStrategy
    F->>S: play(playlist.songs, audio_engine)
    loop for each song
        S->>AE: play_song(song)
        AE->>AE: current_song = song, is_playing = True
        AE-->>S: prints NOW PLAYING
    end
```

### `player.set_playback_strategy("custom", queue)`

```mermaid
sequenceDiagram
    participant Main as main()
    participant F as MusicPlayerFacade
    participant C as CustomQueueStrategy
    participant SM as StrategyManager

    Main->>F: set_playback_strategy("custom", queue)
    F->>C: create CustomQueueStrategy(queue)
    C-->>F: strategy object
    F->>SM: set_strategy(strategy)
    SM->>SM: self.strategy = strategy
```

---

## AudioEngine State Diagram

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Playing : play_song(song)
    Playing --> Playing : play_song(next song)
    Playing --> Paused : pause()
    Paused --> Playing : resume()
    Playing --> Idle : stop()
    Paused --> Idle : stop()
```

| State | `current_song` | `is_playing` |
|---|---|---|
| Idle | `None` | `False` |
| Playing | a Song | `True` |
| Paused | a Song | `False` |

---

## How Data Moves Between Classes

Data travels in only **three ways**:

| Way | Meaning | Example in this project |
|---|---|---|
| **Parameter** | Hand data into a method | `playlist.add_song(song)` |
| **Return** | Get data back from a method | `playlist = get_playlist(name)` |
| **Store in `self`** | Remember data for later | `self.strategy = strategy` |

Important: objects are **passed by reference, never copied**.
The `Song` in the library, in the playlist and in `custom_queue` is the **same object**, which is why `if song in songs` works.

```
song1 (variable in main)
   │
   ├──> LibraryManager.songs
   ├──> Playlist.songs
   └──> custom_queue
        (all three point to ONE Song object)
```

---

## Sample Output

```
========== MUSIC PLAYER ==========
Song added to library: Kesariya
Song added to library: Tum Hi Ho
Song added to library: Perfect
Song added to library: Believer

Playlist created: My Favorites
Kesariya added to playlist My Favorites
Tum Hi Ho added to playlist My Favorites
Perfect added to playlist My Favorites
Headphones connected successfully

Strategy selected: SequentialStrategy

Playback Mode: Sequential

------------------------------
NOW PLAYING
Song: Kesariya
Artist: Arijit Singh
Output device: Headphones
------------------------------
...
Music paused

Resuming: Perfect
...
Stopped: Perfect
Headphones disconnected

========== APPLICATION FINISHED ==========
```

(The random section will differ on every run because of shuffling.)

---

## Extending the Project

Each extension means **adding a class, not editing old ones**.

| Goal | What to do |
|---|---|
| New device (CarSpeaker) | Add `class CarSpeaker(AudioOutputDevice)` and one line in `DeviceFactory` |
| New mode (Repeat One) | Add `class RepeatStrategy(PlaybackStrategy)` and one branch in `set_playback_strategy` |
| Delete or update a playlist | Add `delete_playlist` and `update_playlist` to `PlaylistManager`, expose them in the Facade |
| Notify UI when the song changes | Add the **Observer** pattern to `AudioEngine` |
| Undo and redo | Add the **Command** pattern |
| Real audio | Replace the `print` calls in `AudioEngine` with a library such as `pygame` |

---

## Known Limitations

1. **Playback is instant.** The strategy loops through all songs immediately, so `pause()` only affects the last song. Real playback needs threads or a timer.
2. **Custom queue is filtered by what you play.** Playing `"My Favorites"` skips songs not in that playlist and prints "not found".
3. **`remove_song` is silent** if the song is not in the playlist.
4. **Singletons are not thread-safe.** Fine here, but real apps need a lock.
5. **Factory uses `if/elif`.** For many device types, a dictionary lookup is cleaner.

---

## One-Line Memory

> **Factory** builds, **Singleton** guarantees one, **Strategy** switches algorithms, **Facade** gives one doorway.
