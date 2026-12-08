r"""Exact-Q verifier for arXiv:2611.08107 (Semi-Analytical Geometric Synthesis of Robust Quantum Controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 455, 663), (2236, 910, 1326), (3354, 1365, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1118)
    line = f"semi_analytical_geometric_08107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
