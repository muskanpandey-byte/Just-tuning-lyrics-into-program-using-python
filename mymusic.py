import sys
import time
lyrics = [
    "Guess my heart, hope to die,",

"To my lover, I'd never lie,",

"He said, Be true, I swear I'd try,",

"In the end it's him & I,",

"He's out his head, I'm out my mind,",

"We got that love, the crazy kind,",

"I am his and, he is mine,",

"In the end it's him & I,",
]
delays = [2,2,2,2,2,2,2,2
          ]
for line in lyrics:
    for char in line:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.05)

    print()
    time.sleep(2)