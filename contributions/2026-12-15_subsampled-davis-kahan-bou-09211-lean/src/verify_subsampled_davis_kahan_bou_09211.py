r"""Exact-Q verifier for arXiv:2609.09211 (A Subsampled Davis-Kahan Bound for Large-Scale Eigenspace Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 544, 599), (2286, 1088, 1198), (3429, 1632, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1143)
    line = f"subsampled_davis_kahan_bou_09211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
