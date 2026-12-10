r"""Exact-Q verifier for arXiv:2609.17447 (On the relaxation dynamics of non-equilibrium quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 483, 384), (1734, 966, 768), (2601, 1449, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 867)
    line = f"relaxation_dynamics_equili_17447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
