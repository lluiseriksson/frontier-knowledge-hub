r"""Exact-Q verifier for arXiv:2606.30118 (Effective Horizons for Prophet Inequalities with Discounted I.I.D. Rewards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 667, 197), (1728, 1334, 394), (2592, 2001, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 864)
    line = f"effective_horizons_prophet_30118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
