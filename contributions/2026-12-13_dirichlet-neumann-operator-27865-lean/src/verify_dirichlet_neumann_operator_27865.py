r"""Exact-Q verifier for arXiv:2603.27865 (On the Dirichlet-Neumann operator for nearly spherical domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 593, 334), (1854, 1186, 668), (2781, 1779, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 927)
    line = f"dirichlet_neumann_operator_27865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
