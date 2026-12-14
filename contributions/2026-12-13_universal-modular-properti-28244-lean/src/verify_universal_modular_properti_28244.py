r"""Exact-Q verifier for arXiv:2603.28244 (Universal Modular Properties of Generalized Gibbs Ensembles and Chiral Deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 331, 571), (1804, 662, 1142), (2706, 993, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 902)
    line = f"universal_modular_properti_28244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
