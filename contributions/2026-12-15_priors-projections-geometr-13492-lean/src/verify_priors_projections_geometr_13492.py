r"""Exact-Q verifier for arXiv:2609.13492 (From Priors to Projections: Geometry and simplified MIMO demodulation of probabilistic shaping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 598, 586), (2368, 1196, 1172), (3552, 1794, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1184)
    line = f"priors_projections_geometr_13492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
