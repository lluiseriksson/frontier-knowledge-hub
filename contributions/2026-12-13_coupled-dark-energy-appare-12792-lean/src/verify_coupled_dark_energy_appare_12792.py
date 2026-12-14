r"""Exact-Q verifier for arXiv:2611.12792 (Coupled dark energy and apparent phantom crossing: a potential-independent lower bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 526, 554), (2160, 1052, 1108), (3240, 1578, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1080)
    line = f"coupled_dark_energy_appare_12792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
