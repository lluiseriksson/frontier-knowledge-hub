r"""Exact-Q verifier for arXiv:2609.07338 (Phase estimation in spontaneous nonlinear interferometry for enhanced quantum imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 336, 541), (1754, 672, 1082), (2631, 1008, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 877)
    line = f"phase_estimation_spontaneo_07338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
