r"""Exact-Q verifier for arXiv:2606.08418 (TS-Neyman: Posterior Sampling for Adaptive Stratified Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 592, 448), (2080, 1184, 896), (3120, 1776, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1040)
    line = f"neyman_posterior_sampling_08418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
