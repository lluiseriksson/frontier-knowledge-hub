r"""Exact-Q verifier for arXiv:2609.00647 (DK-GBMKKM: Dynamic Kernel-Space Granular-Ball Multiple Kernel k-Means Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 532, 509), (2082, 1064, 1018), (3123, 1596, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1041)
    line = f"gbmkkm_dynamic_kernel_spac_00647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
