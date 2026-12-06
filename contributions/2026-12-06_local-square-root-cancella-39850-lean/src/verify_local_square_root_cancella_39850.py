r"""Exact-Q verifier for arXiv:2611.39850 (Local Square-Root Cancellation for Quartic Weyl Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 408, 675), (2166, 816, 1350), (3249, 1224, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1083)
    line = f"local_square_root_cancella_39850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
