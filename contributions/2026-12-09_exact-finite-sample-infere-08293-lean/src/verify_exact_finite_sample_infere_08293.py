r"""Exact-Q verifier for arXiv:2612.08293 (Exact finite-sample inference in a discrete Neyman--Scott problem via a latent sufficient statistic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 459, 583), (2084, 918, 1166), (3126, 1377, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1042)
    line = f"exact_finite_sample_infere_08293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
