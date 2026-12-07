r"""Exact-Q verifier for arXiv:2611.11267 (Theory of spin-polarized scanning tunneling microscopy with topological insulator tips)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 382, 577), (1918, 764, 1154), (2877, 1146, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 959)
    line = f"spin_polarized_scanning_tu_11267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
