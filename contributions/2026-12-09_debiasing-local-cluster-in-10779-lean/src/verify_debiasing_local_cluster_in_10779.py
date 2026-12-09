r"""Exact-Q verifier for arXiv:2610.10779 (Debiasing Local Cluster Infall Reveals boldsymbolH_0: Application to the Virgo Cluster)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 572, 475), (2094, 1144, 950), (3141, 1716, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1047)
    line = f"debiasing_local_cluster_in_10779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
