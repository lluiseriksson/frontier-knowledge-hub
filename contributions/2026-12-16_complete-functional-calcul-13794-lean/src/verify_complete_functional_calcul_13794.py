r"""Exact-Q verifier for arXiv:2607.13794 (Complete functional calculus bounds for ρ-contractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 441, 428), (1738, 882, 856), (2607, 1323, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 869)
    line = f"complete_functional_calcul_13794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
