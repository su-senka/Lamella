"""
xoshiro256** RNG — identical algorithm to Tessa.Solver.Xoshiro256StarStar in C#.
Seeded via splitmix64 so a single integer expands to the full 256-bit state.

Usage:
    from core import rng
    rng.init(42)           # call once before running the solver
    x = rng.next_double()  # [0, 1)
    n = rng.next_int(1, 3) # inclusive, maps to C# rng.Next(1, 4)
    v = rng.uniform(lo, hi)
"""

from __future__ import annotations

_MASK = (1 << 64) - 1


def _rotl64(x: int, k: int) -> int:
    return ((x << k) | (x >> (64 - k))) & _MASK


def _splitmix64(state: int) -> tuple[int, int]:
    """One step: returns (output, new_state)."""
    state = (state + 0x9E3779B97F4A7C15) & _MASK
    z = state
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & _MASK
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & _MASK
    return (z ^ (z >> 31)) & _MASK, state


class Xoshiro256StarStar:
    """
    xoshiro256** — reference: https://prng.di.unimi.it/xoshiro256starstar.c
    State: four uint64 values initialised from a single integer via splitmix64.
    """

    __slots__ = ("_s",)

    def __init__(self, seed: int) -> None:
        seed &= _MASK
        s = seed
        self._s: list[int] = []
        for _ in range(4):
            result, s = _splitmix64(s)
            self._s.append(result)

    def next_uint64(self) -> int:
        s = self._s
        result = (_rotl64(s[1] * 5, 7) * 9) & _MASK
        t = (s[1] << 17) & _MASK
        s[2] ^= s[0]
        s[3] ^= s[1]
        s[1] ^= s[2]
        s[0] ^= s[3]
        s[2] ^= t
        s[3] = _rotl64(s[3], 45)
        return result

    def next_double(self) -> float:
        """Uniform double in [0, 1) — top 53 bits of next_uint64."""
        return (self.next_uint64() >> 11) * (1.0 / (1 << 53))

    def next_int(self, lo: int, hi: int) -> int:
        """Uniform integer in [lo, hi] inclusive — mirrors C# rng.Next(lo, hi+1)."""
        n = hi - lo + 1
        return lo + int(self.next_uint64() % n)

    def uniform(self, lo: float, hi: float) -> float:
        """Uniform float in [lo, hi)."""
        return lo + (hi - lo) * self.next_double()


# ── Module-level singleton ────────────────────────────────────────────────────

_instance: Xoshiro256StarStar | None = None


def init(seed: int) -> None:
    """Initialise the module RNG. Must be called before the solver runs."""
    global _instance
    _instance = Xoshiro256StarStar(seed)


def _get() -> Xoshiro256StarStar:
    if _instance is None:
        raise RuntimeError("rng.init(seed) must be called before using the RNG")
    return _instance


def next_double() -> float:
    return _get().next_double()


def next_int(lo: int, hi: int) -> int:
    """Inclusive on both ends: [lo, hi]."""
    return _get().next_int(lo, hi)


def uniform(lo: float, hi: float) -> float:
    return _get().uniform(lo, hi)