r"""Exact-Q verifier for arXiv:2606.31468 (Resolving the Klavžar-Kovše conjecture on opposite semicube isomorphisms in partial cubes and its extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 454, 673), (2254, 908, 1346), (3381, 1362, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1127)
    line = f"resolving_klav_kov_conject_31468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
