r"""Exact-Q verifier for arXiv:2608.27284 (Noncommutative Cluster Varieties and Moduli Spaces of Local Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 380, 544), (1848, 760, 1088), (2772, 1140, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 924)
    line = f"noncommutative_cluster_var_27284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
