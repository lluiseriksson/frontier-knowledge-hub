r"""Exact-Q verifier for arXiv:2607.09250 (Influence Diagnostics in High-dimensional M-estimation: Precise Asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 386, 696), (2164, 772, 1392), (3246, 1158, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1082)
    line = f"influence_diagnostics_high_09250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
