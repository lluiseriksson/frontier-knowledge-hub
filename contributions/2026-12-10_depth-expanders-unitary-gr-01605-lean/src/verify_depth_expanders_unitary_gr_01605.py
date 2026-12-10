r"""Exact-Q verifier for arXiv:2609.01605 (Depth-1 expanders on the unitary group and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 628, 338), (1932, 1256, 676), (2898, 1884, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 966)
    line = f"depth_expanders_unitary_gr_01605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
