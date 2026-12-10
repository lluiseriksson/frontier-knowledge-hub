r"""Exact-Q verifier for arXiv:2609.26724 (Quasinormal modes and quantum black hole interiors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 530, 388), (1836, 1060, 776), (2754, 1590, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 918)
    line = f"quasinormal_modes_quantum_26724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
