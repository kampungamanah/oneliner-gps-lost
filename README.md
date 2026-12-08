# oneliner-gps-lost

Entry for the make.fun [bounty](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52) "The GPS Has No Idea Where You Are".

![bounty](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)
![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/kampungamanah/oneliner-gps-lost/rank.svg)
![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/kampungamanah/oneliner-gps-lost/reward.svg)

## What it does

`main.py` writes exactly one line of dialogue — a GPS unit speaking
calmly to a driver who is completely lost — to `/output/entry.txt`,
as the bounty harness requires. The text is UTF-8 and well inside
the 1–200 character gate.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

For a local check without touching `/output`, point `OUTPUT_DIR`
at a scratch directory:

```sh
OUTPUT_DIR=/tmp/gps-output-check python3 main.py
cat /tmp/gps-output-check/entry.txt
```

## License

MIT — see `LICENSE`.
