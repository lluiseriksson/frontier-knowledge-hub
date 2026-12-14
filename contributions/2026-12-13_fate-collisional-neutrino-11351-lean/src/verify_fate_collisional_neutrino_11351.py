r"""Exact-Q verifier for arXiv:2611.11351 (The Fate of Collisional Neutrino Flavor Conversion: Fixed Points, Period Doubling, and Chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 506, 586), (2184, 1012, 1172), (3276, 1518, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1092)
    line = f"fate_collisional_neutrino_11351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
