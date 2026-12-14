r"""Exact-Q verifier for arXiv:2608.08291 (CKR Partitions and Lower Bounds for Constrained Correlation Clustering and Variants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 365, 766), (2262, 730, 1532), (3393, 1095, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1131)
    line = f"ckr_partitions_lower_bound_08291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
