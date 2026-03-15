
import time
from threading import Thread, Lock
import sys

lock = Lock()

def animate_text(text, delay=0.1):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)

def sing_song():
    lyrics = [
        ("\n""just trust me, you'll be fine", 0.09),
        ("And when i'm back in Chicago,i feel it", 0.09),
        ("Another version of me, I was in it", 0.09),
        ("I have Goodbye to the end of Begining", 0.08),
        ("Goodbye, goodbye, goodbye, goodbye""\n", 0.1)
    ]
    
    delays = [ 0, 5.0, 11.0, 17.0, 20.8]
    
    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        delay = delays[i]
        t = Thread(target=sing_lyric, args=(lyric, delay, speed)) 
        threads.append(t)
        t.start()
    
    for thread in threads:
        thread.join()

if __name__== "__main__":
     sing_song()
      