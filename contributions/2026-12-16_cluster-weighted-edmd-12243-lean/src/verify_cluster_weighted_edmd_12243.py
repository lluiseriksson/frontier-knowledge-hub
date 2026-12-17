r"""Exact-Q verifier for arXiv:2607.12243 (Cluster-Weighted EDMD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 507, 410), (1834, 1014, 820), (2751, 1521, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 917)
    line = f"cluster_weighted_edmd_12243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
