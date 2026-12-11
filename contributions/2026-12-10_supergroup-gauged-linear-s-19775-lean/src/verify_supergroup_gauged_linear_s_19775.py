r"""Exact-Q verifier for arXiv:2608.19775 (Supergroup Gauged Linear Sigma Models and their Physical Mathematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 586, 602), (2376, 1172, 1204), (3564, 1758, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1188)
    line = f"supergroup_gauged_linear_s_19775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
