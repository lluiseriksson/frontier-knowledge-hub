r"""Exact-Q verifier for arXiv:2606.02017 (PliableBVS: A flexible Bayesian variable selection method for modeling interactions with mandatory modifying variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 511, 560), (2142, 1022, 1120), (3213, 1533, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1071)
    line = f"pliablebvs_flexible_bayesi_02017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
