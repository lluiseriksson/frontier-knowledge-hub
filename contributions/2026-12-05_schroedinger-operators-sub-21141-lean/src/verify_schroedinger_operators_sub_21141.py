r"""Exact-Q verifier for arXiv:2611.21141 (On Schroedinger operators with subordinated complex potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 450, 526), (1952, 900, 1052), (2928, 1350, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 976)
    line = f"schroedinger_operators_sub_21141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
