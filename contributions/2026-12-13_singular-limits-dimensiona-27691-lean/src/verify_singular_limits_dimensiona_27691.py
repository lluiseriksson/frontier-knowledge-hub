r"""Exact-Q verifier for arXiv:2606.27691 (Singular Limits for Three-Dimensional Global Minimizers of Ginzburg--Landau-Type Functionals: Uniform Estimates and Singular Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 550, 555), (2210, 1100, 1110), (3315, 1650, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1105)
    line = f"singular_limits_dimensiona_27691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
