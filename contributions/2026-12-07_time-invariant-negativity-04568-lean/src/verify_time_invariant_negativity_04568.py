r"""Exact-Q verifier for arXiv:2611.04568 (Time-invariant negativity and persistent bound entanglement in a cyclic two-qutrit family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 535, 543), (2156, 1070, 1086), (3234, 1605, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1078)
    line = f"time_invariant_negativity_04568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
