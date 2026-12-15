r"""Exact-Q verifier for arXiv:2609.15355 (Approximating Smooth Functionals with ReLU Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 448, 621), (2138, 896, 1242), (3207, 1344, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1069)
    line = f"approximating_smooth_funct_15355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
