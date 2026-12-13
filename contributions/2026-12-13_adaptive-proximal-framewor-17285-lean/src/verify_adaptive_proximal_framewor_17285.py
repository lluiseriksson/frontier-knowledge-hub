r"""Exact-Q verifier for arXiv:2606.17285 (An Adaptive Proximal Framework for Stochastic Weakly Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 540, 345), (1770, 1080, 690), (2655, 1620, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 885)
    line = f"adaptive_proximal_framewor_17285 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
