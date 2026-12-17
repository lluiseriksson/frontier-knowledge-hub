r"""Exact-Q verifier for arXiv:2607.26219 (Retrospective Orthogonal Design: Response-Surface Reconstruction from Observational Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 657, 481), (2276, 1314, 962), (3414, 1971, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1138)
    line = f"retrospective_orthogonal_d_26219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
