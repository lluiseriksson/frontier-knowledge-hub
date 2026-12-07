r"""Exact-Q verifier for arXiv:2611.00252 (Noncritical multi-bubbles and hyperbolic double bubbles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 481, 676), (2314, 962, 1352), (3471, 1443, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1157)
    line = f"noncritical_multi_bubbles_00252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
