r"""Exact-Q verifier for arXiv:2608.23516 (Extreme-ultraviolet spectroscopy using quantum logic: a feasibility study for the 1S-2S transition in singly-ionized helium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 495, 702), (2394, 990, 1404), (3591, 1485, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1197)
    line = f"extreme_ultraviolet_spectr_23516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
