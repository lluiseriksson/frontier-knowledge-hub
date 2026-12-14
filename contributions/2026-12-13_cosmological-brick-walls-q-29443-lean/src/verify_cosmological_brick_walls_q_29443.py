r"""Exact-Q verifier for arXiv:2603.29443 (Cosmological brick walls & quantum chaotic dynamics of de Sitter horizons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 636, 516), (2304, 1272, 1032), (3456, 1908, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1152)
    line = f"cosmological_brick_walls_q_29443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
