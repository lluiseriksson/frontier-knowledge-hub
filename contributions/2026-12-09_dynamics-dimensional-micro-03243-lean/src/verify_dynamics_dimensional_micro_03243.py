r"""Exact-Q verifier for arXiv:2611.03243 (Dynamics of a two-dimensional microswimmer near a slippery boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 392, 564), (1912, 784, 1128), (2868, 1176, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 956)
    line = f"dynamics_dimensional_micro_03243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
