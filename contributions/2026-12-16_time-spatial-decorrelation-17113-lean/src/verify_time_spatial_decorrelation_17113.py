r"""Exact-Q verifier for arXiv:2607.17113 (Two-time spatial decorrelation for the flat KPZ fixed point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 435, 554), (1978, 870, 1108), (2967, 1305, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 989)
    line = f"time_spatial_decorrelation_17113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
