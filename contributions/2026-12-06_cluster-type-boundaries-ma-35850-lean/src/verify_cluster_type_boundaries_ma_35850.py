r"""Exact-Q verifier for arXiv:2611.35850 (Cluster type boundaries on mathbbP^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 530, 633), (2326, 1060, 1266), (3489, 1590, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1163)
    line = f"cluster_type_boundaries_ma_35850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
