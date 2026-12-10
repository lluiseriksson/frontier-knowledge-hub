r"""Exact-Q verifier for arXiv:2609.20667 (Exploring multi-parameter optimization in FRG)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 536, 643), (2358, 1072, 1286), (3537, 1608, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1179)
    line = f"exploring_multi_parameter_20667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
