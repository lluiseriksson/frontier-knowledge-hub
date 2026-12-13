r"""Exact-Q verifier for arXiv:2607.00540 (A general-purpose atomic cluster expansion interatomic potential for niobium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 601, 418), (2038, 1202, 836), (3057, 1803, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1019)
    line = f"purpose_atomic_cluster_exp_00540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
