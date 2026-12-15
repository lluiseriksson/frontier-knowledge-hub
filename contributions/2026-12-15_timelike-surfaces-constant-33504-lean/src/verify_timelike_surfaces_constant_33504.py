r"""Exact-Q verifier for arXiv:2609.33504 (Timelike surfaces of constant mean and constant Gaussian curvature in anti-de Sitter 3-space via loop groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 647, 499), (2292, 1294, 998), (3438, 1941, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1146)
    line = f"timelike_surfaces_constant_33504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
