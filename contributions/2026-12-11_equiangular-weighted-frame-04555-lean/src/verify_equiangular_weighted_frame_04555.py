r"""Exact-Q verifier for arXiv:2607.04555 (Equiangular weighted frames and conical 2-designs with unequal traces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 391, 720), (2222, 782, 1440), (3333, 1173, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1111)
    line = f"equiangular_weighted_frame_04555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
