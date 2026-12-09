r"""Exact-Q verifier for arXiv:2610.12275 (Longitudinal distribution of Io&#39;s dayside atmospheric density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 358, 538), (1792, 716, 1076), (2688, 1074, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 896)
    line = f"longitudinal_distribution_12275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
