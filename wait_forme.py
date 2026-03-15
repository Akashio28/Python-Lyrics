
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
        ("Wait for me to came home", 0.1),
        ("Wait for me to came home", 0.08),
        ("And if you Heart me", 0.09),
        ("That's okay ,baby ,only Words Bleed", 0.07),
        ("Inside these Pages, you just hold me", 0.07),
        ("And I won't ever let you go",0.01),
        ("Wait for me to came home", 0.01)
        

     ]
    
    delays = [ 0.5, 0.9, 4.1, 5.0, 6.8, 9.0, 11.0, ]
    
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
