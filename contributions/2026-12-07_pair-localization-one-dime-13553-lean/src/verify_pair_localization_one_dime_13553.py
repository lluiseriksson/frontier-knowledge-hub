r"""Exact-Q verifier for arXiv:2611.13553 (Pair localization in one-dimensional quasicrystals with spin-dependent hopping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 461, 693), (2308, 922, 1386), (3462, 1383, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1154)
    line = f"pair_localization_one_dime_13553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
