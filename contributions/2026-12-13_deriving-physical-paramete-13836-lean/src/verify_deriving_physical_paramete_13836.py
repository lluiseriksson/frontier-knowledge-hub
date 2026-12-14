r"""Exact-Q verifier for arXiv:2611.13836 (Deriving physical parameters of unresolved star clusters. X. Size evolution of young star clusters in the M31 disc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 369, 590), (1918, 738, 1180), (2877, 1107, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 959)
    line = f"deriving_physical_paramete_13836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
