import os

class AudioFile:
    def __init__(self,name):
        self.name = name
        self.opened=0
        self.played=0

    def open(self):
        self.opened+=1

    def play(self,seconds):
        self.played+=seconds

class AudioTracker:
    def __init__(self,folder):
        self.folder=folder
        self.files={}
        self._load_files()

    def _load_files(self):
        for f in os.listdir(self.folder):
            if f.endswith((".mp3", ".wav", ".s")):
                self.files[f] = AudioFile(f)

    def open_file(self,filename):
        if filename in self.files:
            self.files[filename].open()

    def play_file(self,filename,seconds):
        if filename in self.files:
            self.files[filename].play(seconds)

    def summary(self):
        if not self.files:
            print("No files found")
            return
        most_opened=max(self.files.values(),key=lambda x: x.opened)
        most_played=max(self.files.values(),key=lambda x: x.played)

        for f in self.files.values():
            print(f"{f.name}: opened {f.opened} times, played {f.played} seconds")
        print("Most opened:",most_opened.name)
        print("Most played:",most_played.name)


tracker=AudioTracker("audios")

tracker.open_file("song1.mp3")
tracker.play_file("song1.mp3",30)

tracker.open_file("song2.mp3")
tracker.play_file("song2.mp3",50)

tracker.open_file("song1.mp3")
tracker.play_file("song1.mp3",30)

tracker.summary()
