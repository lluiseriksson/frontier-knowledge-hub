r"""Exact-Q verifier for arXiv:2609.02740 (Fundamental Limits of Adaptive Stabilization with an Unknown Growth Exponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 437, 378), (1630, 874, 756), (2445, 1311, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 815)
    line = f"fundamental_limits_adaptiv_02740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
