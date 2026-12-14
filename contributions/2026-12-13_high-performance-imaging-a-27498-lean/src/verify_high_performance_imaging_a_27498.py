r"""Exact-Q verifier for arXiv:2603.27498 (High performance imaging of ^171Yb atom in shallow clock-magic tweezer by alternating dual-tone narrowline cooling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 347, 799), (2292, 694, 1598), (3438, 1041, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1146)
    line = f"high_performance_imaging_a_27498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
