# fireflies

A field of fireflies in your terminal. They start out blinking whenever they feel like it, and after a while the whole field is flashing together.

```
python3 fireflies.py
```

Ctrl+C to stop. No installs, just Python 3.

## How it works

Each firefly has a little clock. When it fills up, the firefly flashes and the clock starts over.

When a firefly sees a neighbour flash, its own clock gets pushed forward a bit, more if it was almost ready to flash anyway. Nobody is in charge and nobody can see the whole field, but they still end up in sync. Real fireflies in Southeast Asia actually do this.

The bar at the bottom shows how in sync they are.

## Things to try

```
python3 fireflies.py -n 300        # more fireflies
python3 fireflies.py -p 0.1        # they sync up way faster
python3 fireflies.py -r 8          # short sighted, small groups form
python3 fireflies.py -s 42         # same night every time
```
