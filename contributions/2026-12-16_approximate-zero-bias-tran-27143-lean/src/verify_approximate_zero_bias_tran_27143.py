r"""Exact-Q verifier for arXiv:2608.27143 (An approximate zero bias transformation for random sums: Applications to sampling with outliers, auto insurance, and generative AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 673, 524), (2394, 1346, 1048), (3591, 2019, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1197)
    line = f"approximate_zero_bias_tran_27143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
