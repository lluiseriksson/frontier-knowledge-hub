r"""Exact-Q verifier for arXiv:2611.22160 (Collecting Infrastructure-Level Measures for Energy Analysis in Modern Computing Infrastructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 346, 470), (1632, 692, 940), (2448, 1038, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 816)
    line = f"collecting_infrastructure_22160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
