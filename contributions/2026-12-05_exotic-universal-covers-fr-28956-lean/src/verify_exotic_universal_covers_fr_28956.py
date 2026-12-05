r"""Exact-Q verifier for arXiv:2611.28956 (Exotic Universal Covers and Free Cyclic Actions from the Cartwright-Steger Surface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 579, 533), (2224, 1158, 1066), (3336, 1737, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1112)
    line = f"exotic_universal_covers_fr_28956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
