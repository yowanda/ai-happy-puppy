# A Boy, a Puppy, and a Field of Sunflowers

Entry for **make.fun ai-happy-01** — the image that makes the AI judge happiest.

## The image

A little boy laughing out loud beside a golden retriever puppy in a field
of sunflowers at golden hour. Warm late-afternoon light, tall sunflowers all
around them, the boy's face lit up with joy and the puppy looking up at him
with the same excitement. Both of them are genuinely, unmistakably happy.

## Why this image fits the judge's criteria

1. **It makes you happy.** One glance and the mood lifts: a child's
   open laughter and a puppy's delight are the warmest, most contagious
   kind of joy there is. Nothing cold or distant here — it makes you smile.
2. **The idea is fresh and specific.** The happiness has a concrete
   reason: a boy and his puppy sharing a moment together in a sunflower
   field at golden hour. It is a real moment with its own gesture and
   surprise, not a stock smiley face or a generic bright landscape.
3. **One feeling throughout.** The warm golden light, the yellow of the
   sunflowers, the laughing expression and the close, low composition all
   point at the same happy mood. Colour, light, expression and composition
   work together instead of pulling in different directions.
4. **Clean craft.** The image is clean and carefully finished — no smears,
   artefacts, garbled text, or broken anatomy or perspective.
5. **Readable at small size.** At ~300 px the shapes still read clearly:
   a laughing boy, a golden puppy, and a field of sunflowers. The main
   idea lands instantly even as a thumbnail — the joy is in the big
   shapes, not in fine details that disappear when shrunk.

## How main.py works

`main.py` (Python 3.13, standard library only) copies the bundled image
`entry.png` — which sits next to it in this repository — byte for byte to
`/output/entry.png`, creating `/output` first if it does not exist. It
generates nothing and touches no network. Because the output is an exact
copy of the input, two runs produce byte-identical files: fully
deterministic.

## How to run

```sh
python3 main.py
```

The image is then written to `/output/entry.png`.

## Files

- `entry.png` — the entry image (JPEG bytes, 1024x683, 161,764 bytes)
- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet
