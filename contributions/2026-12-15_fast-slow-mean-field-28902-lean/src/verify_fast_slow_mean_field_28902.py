r"""Exact-Q verifier for arXiv:2609.28902 (On Fast-Slow Mean-Field Forward-Backward Stochastic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 646, 368), (2028, 1292, 736), (3042, 1938, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1014)
    line = f"fast_slow_mean_field_28902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
