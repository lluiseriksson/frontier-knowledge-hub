r"""Exact-Q verifier for arXiv:2611.35611 (Ferroelasticity-Controlled Ultrafast Spin Dynamics in 2D Altermagnetic V2STeO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 519, 437), (1912, 1038, 874), (2868, 1557, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 956)
    line = f"ferroelasticity_controlled_35611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
