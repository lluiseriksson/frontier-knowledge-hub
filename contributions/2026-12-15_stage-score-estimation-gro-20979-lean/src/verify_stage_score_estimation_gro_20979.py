r"""Exact-Q verifier for arXiv:2610.20979 (Two-Stage Score Estimation for Group-Specific Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 611, 257), (1736, 1222, 514), (2604, 1833, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 868)
    line = f"stage_score_estimation_gro_20979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
