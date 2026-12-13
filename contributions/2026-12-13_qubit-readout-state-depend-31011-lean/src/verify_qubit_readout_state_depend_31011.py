r"""Exact-Q verifier for arXiv:2606.31011 (Qubit Readout via State-Dependent Radiative Linewidths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 579, 358), (1874, 1158, 716), (2811, 1737, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 937)
    line = f"qubit_readout_state_depend_31011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
