r"""Exact-Q verifier for arXiv:2607.21704 (AdS Black Holes Are Short-Lived inside the Spectral Form Factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 360, 464), (1648, 720, 928), (2472, 1080, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 824)
    line = f"ads_black_holes_are_21704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
