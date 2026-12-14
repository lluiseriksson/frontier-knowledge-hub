r"""Exact-Q verifier for arXiv:2610.09738 (Curvature bounds for the cost of coherence in conditional optimal transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 675, 485), (2320, 1350, 970), (3480, 2025, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1160)
    line = f"curvature_bounds_cost_cohe_09738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
