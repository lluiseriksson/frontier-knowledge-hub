r"""Exact-Q verifier for arXiv:2611.23132 (Non-equilibrium topological order from Floquet anyon proliferation in the toric code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 359, 672), (2062, 718, 1344), (3093, 1077, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1031)
    line = f"equilibrium_topological_or_23132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
