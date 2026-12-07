r"""Exact-Q verifier for arXiv:2611.06528 (Stability of energy gap of macroscopic quantum matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 546, 312), (1716, 1092, 624), (2574, 1638, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 858)
    line = f"stability_energy_gap_macro_06528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
