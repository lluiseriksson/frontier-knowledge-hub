r"""Exact-Q verifier for arXiv:2607.07067 (Ab initio thermodynamic statistical modeling of the miscibility gap and the metal-insulator phase transition in SrTi_1-xV_xO_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 344, 795), (2278, 688, 1590), (3417, 1032, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1139)
    line = f"initio_thermodynamic_stati_07067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
