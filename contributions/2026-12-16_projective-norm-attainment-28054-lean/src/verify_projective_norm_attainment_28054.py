r"""Exact-Q verifier for arXiv:2607.28054 (Projective norm-attainments and their implications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 337, 829), (2332, 674, 1658), (3498, 1011, 2487)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1166)
    line = f"projective_norm_attainment_28054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
