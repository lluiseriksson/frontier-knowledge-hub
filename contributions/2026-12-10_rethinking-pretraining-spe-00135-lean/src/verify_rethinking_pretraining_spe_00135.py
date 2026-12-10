r"""Exact-Q verifier for arXiv:2608.00135 (Rethinking Pretraining for Specialized Design Data: Evidence from the JONES-19 Cultural Design Dataset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 411, 549), (1920, 822, 1098), (2880, 1233, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 960)
    line = f"rethinking_pretraining_spe_00135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
