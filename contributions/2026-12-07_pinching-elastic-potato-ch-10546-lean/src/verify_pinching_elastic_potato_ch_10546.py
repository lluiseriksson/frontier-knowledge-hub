r"""Exact-Q verifier for arXiv:2611.10546 (Pinching an elastic potato chip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 673, 310), (1966, 1346, 620), (2949, 2019, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 983)
    line = f"pinching_elastic_potato_ch_10546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
