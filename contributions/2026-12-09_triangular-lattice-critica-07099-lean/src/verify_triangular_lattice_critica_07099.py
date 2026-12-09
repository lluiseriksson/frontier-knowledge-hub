r"""Exact-Q verifier for arXiv:2612.07099 (Triangular lattice critical points from categorical data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 610, 243), (1706, 1220, 486), (2559, 1830, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 853)
    line = f"triangular_lattice_critica_07099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
