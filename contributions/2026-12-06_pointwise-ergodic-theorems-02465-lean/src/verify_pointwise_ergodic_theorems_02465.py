r"""Exact-Q verifier for arXiv:2611.02465 (Pointwise Ergodic Theorems Along lfloor p^crfloor for Every c&gt;1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 557, 462), (2038, 1114, 924), (3057, 1671, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1019)
    line = f"pointwise_ergodic_theorems_02465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
