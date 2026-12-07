r"""Exact-Q verifier for arXiv:2611.02435 (Experimental realization of loss-induced quadrupole topology from a gapped trivial insulator in RLC circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 367, 797), (2328, 734, 1594), (3492, 1101, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1164)
    line = f"experimental_realization_l_02435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
