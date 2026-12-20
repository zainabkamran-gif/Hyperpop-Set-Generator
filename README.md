# Hyperpop Set Generator

A small Python project that takes a library of hyperpop tracks, scores how well each pair blends together, and finds an order that keeps the whole set flowing smoothly.

![DJ set chart](set.png)

## The problem

DJs blend one song into the next. A transition sounds smooth when the two songs have a similar tempo, compatible musical keys, and similar energy. It sounds jarring when they don't. Given a pile of songs, which order gives the smoothest set?

## Why hyperpop

Hyperpop is a good stress test for a DJ set generator. The 10 tracks in my test library range from about 111 to 160 BPM and jump between many different keys, so it is easy to build a set that clashes. I also love the genre, and I wanted to build something around music I actually listen to.

## How it works

**1. Describe each song.** Every track has three features: BPM (tempo), key (on the Camelot wheel, like `8A`), and energy (1 to 10).

**2. Score every pair of songs.** Each song is a node in a graph. The cost of moving from song A to song B combines three penalties, and a lower cost means a better blend:

```
cost = |BPM difference| + 1.5 * key distance + 0.7 * |energy difference|
```

Key distance counts steps around the Camelot wheel, which loops from 12 back to 1, with an extra step when switching between major and minor.

**3. Find a good order.** Picking the best order is a traveling-salesman-style problem, so I compared several approaches:

- **Random shuffles** as a baseline (1,000 trials)
- **Greedy:** always play the cheapest next song
- **Greedy from the best start:** run greedy from every possible first song and keep the cheapest result

## Results

Tested on a 10-song hyperpop library (total cost of the full set, lower is better):

| Method | Total cost |
| --- | --- |
| Average random order | 197.6 |
| Best of 1,000 random orders | 133.8 |
| Greedy from the first song | 133.2 |
| **Greedy from the best start** | **113.0** |

Greedy from the best start was about 43% cheaper than a random order and about 15% cheaper than plain greedy. It also beat the best of 1,000 random shuffles.

The resulting set runs from fast to slow, moving from about 160 BPM down to about 111 BPM. The program found that shape using only tempo, key, and energy.

Plain greedy depends heavily on its starting song, because it saves the hardest transition for the end and pays for it all at once. Trying every starting song fixed most of that.

## Run it yourself

```
pip install pandas matplotlib
python dj.py
```

`songs.csv` holds the library in this format:

```
title,bpm,key,energy
dis moi,133,3B,7
ipod touch,138,4A,7
```

If a title contains a comma, wrap it in quotes.

## Limitations

- **Small dataset.** Ten songs is enough to show the method works, but not enough to say much about how it scales.
- **One person's taste in one genre.** The library is my own hyperpop picks, so the results might look different on other kinds of music.
- **Greedy is a heuristic.** It is not guaranteed to find the best possible order. With 6 songs I checked every ordering by brute force and confirmed that greedy from the best start matched it, but brute force becomes impractical past roughly 10 songs.
- **Imperfect inputs.** BPM and key came from public lookup sites, which sometimes disagree with each other. Energy values are partly my own estimates.
- **Hand-picked weights.** The 1.0 / 1.5 / 0.7 weights in the cost function were chosen by judgment, not tuned or validated against real DJ sets.

## Next steps

- Try beam search and simulated annealing to improve on greedy for larger libraries
- Detect BPM and key directly from audio files with `librosa` instead of typing them in
- Add an energy-curve target (warm up, peak, cool down) to the objective
- Export the final order as an M3U playlist
- Tune the cost weights by comparing against real DJ set data

## Tools

Python, pandas, matplotlib
