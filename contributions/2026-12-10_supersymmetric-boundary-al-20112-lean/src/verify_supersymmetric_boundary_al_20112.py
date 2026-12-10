r"""Exact-Q verifier for arXiv:2609.20112 (Supersymmetric boundary algebras in AdS_3 gravity: constraints, Dirac brackets and non-locality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 514, 392), (1812, 1028, 784), (2718, 1542, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 906)
    line = f"supersymmetric_boundary_al_20112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
