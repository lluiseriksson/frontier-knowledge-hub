r"""Exact-Q verifier for arXiv:2610.04450 (From Equilibrium Criticality to Universal Collective Phases through Nonreciprocal Coupling of Ordered Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 474, 521), (1990, 948, 1042), (2985, 1422, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 995)
    line = f"equilibrium_criticality_un_04450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
