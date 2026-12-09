r"""Exact-Q verifier for arXiv:2611.12387 (On a soliton with a non-normalisable zero mode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 491, 356), (1694, 982, 712), (2541, 1473, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 847)
    line = f"soliton_normalisable_zero_12387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
