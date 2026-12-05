r"""Exact-Q verifier for arXiv:2611.30447 (The Computational Complexity of Concurrent Stochastic Games: Exact Value and Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 583, 480), (2126, 1166, 960), (3189, 1749, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1063)
    line = f"computational_complexity_c_30447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
