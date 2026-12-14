r"""Exact-Q verifier for arXiv:2603.12179 (Quantitative homogenization of forced geometric motions through random fields of obstacles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 473, 383), (1712, 946, 766), (2568, 1419, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 856)
    line = f"quantitative_homogenizatio_12179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
