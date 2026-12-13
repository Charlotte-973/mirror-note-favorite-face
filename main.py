"""Write one bathroom-mirror note to /output/entry.txt.

Candidates considered (duelled pairwise on the judge's criteria —
real note first, then funny on first read, warm, specific voice,
readable at a glance):
  1. "Morning, love — coffee's made, toothpaste's on your brush, and
     yes, that hair is doing its own thing today."
  2. "You snored like a fridge with a dream, but I made coffee
     anyway. Love you, menace."
  3. "Good morning! Your coffee's by the sink, your keys are NOT in
     your coat, and you're cuter than this mirror thinks."
  4. "Hey sleepyhead: I hid your phone charger in the obvious
     drawer. Coffee first, panic second. Love you."
  5. "I love you, but use my towel again and I'm writing your name
     on the toilet paper. Coffee's ready."
  6. "You look like the before photo, but you're my favorite before
     photo. Coffee's hot, go be brilliant."
  7. "Morning, love — ignore the hair, it had a big night. Coffee's
     made, toothpaste's on your brush, and you're still my favorite
     face."

Duel notes: 3/4/5 are funny but read as grievances (keys, charger,
towel) — a note you'd find, not one you'd be happiest to find. 6 is
mirror-specific but "before photo" lands mean before it lands warm.
1 is warm and concrete but the hair joke is generic. 2 has the best
single joke (the dreaming fridge) and a real partner voice. 7 is
the warmest and most mirror-aware ("favorite face" while you're
looking at it). First version shipped 7.

Revision: 7 alone is warm but its joke ("hair had a big night") is
the softest of the set, and coffee + toothpaste crowds the line.
Merging 2's dreaming-fridge snore with 7's mirror-aware "favorite
face" keeps one concrete caring act (coffee's made), one specific
tease only a partner who slept next to you could write (snore +
hair joined in), and ends warm. That combined line is what ships.
"""

import os

NOTE = (
    "Morning, love — you snored like a fridge dreaming and your "
    "hair joined in, but coffee's made and you're still my "
    "favorite face."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
