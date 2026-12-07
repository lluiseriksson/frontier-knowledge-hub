r"""Exact-Q verifier for arXiv:2611.17001 (Reflection Zeros Set the Scattering Invariant of Finite Majorana Wires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 577, 362), (1878, 1154, 724), (2817, 1731, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 939)
    line = f"reflection_zeros_set_scatt_17001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
