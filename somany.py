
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
        ("\nSo many Adentures could'nt happen today", 0.1),
        ("So many song we forget to play", 0.09),
        ("So many dreams swinging out of the blue", 0.08),
        ("Well let'em come true", 0.07),
        ("Forever young", 0.09),
        ("I want to be forever young",0.08),
        ("Do you really want to live Forever?", 0.07),
        ("forever and everr\n", 0.14)

     ]
    
    delays = [ 0.1, 2.8, 7.5, 10.9,14.5, 16.9, 21.6, 23.8]
    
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
