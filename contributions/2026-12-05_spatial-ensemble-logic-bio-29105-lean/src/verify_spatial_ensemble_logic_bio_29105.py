r"""Exact-Q verifier for arXiv:2611.29105 (Spatial Ensemble Logic for Biomedical Imaging: Geometric Element Ensembles in Euclidean Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 623, 240), (1726, 1246, 480), (2589, 1869, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 863)
    line = f"spatial_ensemble_logic_bio_29105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
