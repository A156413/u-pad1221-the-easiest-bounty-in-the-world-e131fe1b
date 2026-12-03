# petrichor

One word. That's the whole entry.

## The word

**petrichor** — the scent of rain falling on dry earth.

## Why this word

A single word has to do a lot of work: it must sound beautiful, mean
something real, and stick in the mind after one reading. *Petrichor*
does all three.

- **It is beautiful to say.** The soft *p*, the rolling *tr*, the
  open *or* — it sounds like what it describes: something gentle
  arriving after a long dry spell.
- **It names a feeling everyone knows but almost no one can name.**
  The first rain after a drought, dust settling, the air suddenly
  smelling alive. One word holds a whole memory of summer storms,
  childhood afternoons, and relief.
- **It is strange and precise at once.** Coined by scientists in
  1964 from Greek *petra* (stone) and *ichor* (the blood of the
  gods), it is a technical word that escaped the laboratory and
  became poetry. That is exactly what a great word does: it starts
  exact and ends up magical.
- **It carries hope.** Rain after drought is the oldest good news
  there is. A word that smells like that is, quietly, a word about
  second chances.

Most beautiful, most strange, most powerful — *petrichor* is all
three in nine letters.

## How to run

```sh
python3 main.py                 # writes "petrichor\n" to /output/entry.txt
python3 main.py --check         # verify the output file, without writing
python3 main.py --quiet         # write without printing the word
python3 main.py --list          # show metadata about the word and output
```

The output path can be overridden with the `OUTPUT_PATH` environment
variable or the `--output` flag. The program writes exactly the word
plus one trailing newline, sets the file mode to 0644, and reads the
file back byte-for-byte to confirm it matches before exiting.

Pure Python standard library. No dependencies.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the make.fun bounty "The Easiest Bounty in the World":
https://make.fun/?ref=vr99z7h1
