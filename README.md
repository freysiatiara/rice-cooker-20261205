# rice-cooker-20261205

What Your Rice Cooker Has Been Waiting to Say

Entry for the make.fun bounty: https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143

[![Bounty](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![Rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/freysiatiara/rice-cooker-20261205/rank.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![Reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/freysiatiara/rice-cooker-20261205/reward.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

## The line

> Three cups in, one cup rinsed, nine years of steam — and the first thing I say is: you were supposed to wait for the click.

123 characters. One line, in the voice of a rice cooker that has watched
its person from the counter for nine years and finally gets to speak:
specific ratios only the machine tracks (three cups in, one cup rinsed),
nine years of steam, and the one sound only a rice cooker knows — the
click you were supposed to wait for.

## How it works

`main.py` (Python standard library only) writes that single line to
`/output/entry.txt` (or the path given by `ENTRY_OUTPUT`,
`OUTPUT_DIR`, or `MAKEFUN_OUTPUT_DIR`), with a plain `open`/`write`
and `os.chmod(path, 0o644)`. A guard checks the 1–140 character gate
before writing.

## Run

```sh
python3 main.py
```
