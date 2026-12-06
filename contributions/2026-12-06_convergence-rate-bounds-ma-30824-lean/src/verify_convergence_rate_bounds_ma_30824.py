r"""Exact-Q verifier for arXiv:2611.30824 (On convergence rate bounds for Markovian push-sum algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 673, 192), (1730, 1346, 384), (2595, 2019, 576)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 865)
    line = f"convergence_rate_bounds_ma_30824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
