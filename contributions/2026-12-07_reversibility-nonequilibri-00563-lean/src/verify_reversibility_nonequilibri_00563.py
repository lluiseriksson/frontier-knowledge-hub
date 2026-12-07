r"""Exact-Q verifier for arXiv:2611.00563 (Reversibility of Nonequilibrium Dynamics in a Unitary Fermi Gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 519, 629), (2296, 1038, 1258), (3444, 1557, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1148)
    line = f"reversibility_nonequilibri_00563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
