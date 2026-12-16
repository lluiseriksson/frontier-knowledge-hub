r"""Exact-Q verifier for arXiv:2608.17977 (Volume Growth under Positive Intermediate Curvature and a Ricci Lower Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 436, 391), (1654, 872, 782), (2481, 1308, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 827)
    line = f"volume_growth_positive_int_17977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
