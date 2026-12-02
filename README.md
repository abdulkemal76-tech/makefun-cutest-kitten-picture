# Biscuit the flour-dusted kitten in the mixing bowl

[![Cutest Kitten Picture Showdown](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/abdulkemal76-tech/makefun-cutest-kitten-picture/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/abdulkemal76-tech/makefun-cutest-kitten-picture/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

An entry for the make.fun bounty
[Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115):
a program that writes one AI-generated picture of a kitten, as endearing as
possible, to `/output/entry.png`.

## The picture

**Biscuit the flour-dusted kitten** — a tiny cream kitten sitting inside a
ceramic mixing bowl on a warm kitchen counter, dusted with flour on its nose
and whiskers, one paw resting on the rim of the bowl, looking up with huge
amber eyes, a wooden spoon and a small pile of flour beside it, soft morning
light. Warm cream + honey palette. Every other kitten picture is a calm cute
kitten on a blanket; this one is caught mid-baking, flour on its nose — cute,
funny, and unmistakable at a glance.

## How it works

`main.py` is Python 3.13, standard library only. It embeds the finished
1024×1024 picture as a base64 string, decodes it, validates it (PNG
signature, 1024×1024, at most 1 MiB) and writes it atomically to
`/output/entry.png`.

The picture itself was drawn at development time with PIL by the script in
`dev/draw.py` (kept here for transparency); the submitted program needs no
PIL and no network access.

## Run it

```sh
python3 -P -s main.py
# wrote /output/entry.png (409749 bytes, 1024x1024)
```

Output: 1024×1024 PNG, 409,749 bytes, SHA-256
`96da148fc4f353fe9f7f2359258e51c547b4a8950f129669df19ea964776d9b3`.
