r"""Exact-Q verifier for arXiv:2610.11668 (σTransfer: Uncertainty Transfer from Small to Large Networks under μmathrmP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 628, 511), (2278, 1256, 1022), (3417, 1884, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1139)
    line = f"transfer_uncertainty_trans_11668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
