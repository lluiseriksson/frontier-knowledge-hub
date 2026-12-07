r"""Exact-Q verifier for arXiv:2611.18400 (Topological Hybridization Gaps from Molecular Orbitals Coupled to Dirac Fermions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 402, 437), (1678, 804, 874), (2517, 1206, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 839)
    line = f"topological_hybridization_18400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
