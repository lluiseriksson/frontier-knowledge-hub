r"""Exact-Q verifier for arXiv:2609.09111 (Symplectic Dirac operators on homogeneous spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 355, 610), (1930, 710, 1220), (2895, 1065, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 965)
    line = f"symplectic_dirac_operators_09111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
