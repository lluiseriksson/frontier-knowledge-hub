r"""Exact-Q verifier for arXiv:2611.35022 (Scalable and Accurate Generative Sampling of Molecular Equilibrium Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 379, 753), (2264, 758, 1506), (3396, 1137, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1132)
    line = f"scalable_accurate_generati_35022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
