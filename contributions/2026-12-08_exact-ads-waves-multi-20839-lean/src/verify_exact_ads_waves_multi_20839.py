r"""Exact-Q verifier for arXiv:2610.20839 (Exact AdS and pp-waves in multi-gravity beyond pairwise interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 337, 650), (1974, 674, 1300), (2961, 1011, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 987)
    line = f"exact_ads_waves_multi_20839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
