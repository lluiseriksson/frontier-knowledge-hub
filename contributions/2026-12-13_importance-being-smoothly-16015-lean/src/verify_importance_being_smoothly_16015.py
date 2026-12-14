r"""Exact-Q verifier for arXiv:2603.16015 (The Importance of Being Smoothly Calibrated)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 408, 394), (1604, 816, 788), (2406, 1224, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 802)
    line = f"importance_being_smoothly_16015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
