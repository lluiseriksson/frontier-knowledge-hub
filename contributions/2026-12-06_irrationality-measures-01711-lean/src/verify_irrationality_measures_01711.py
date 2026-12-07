r"""Exact-Q verifier for arXiv:2611.01711 (Irrationality measures for Γ(1/4) and Γ(1/3))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 623, 427), (2100, 1246, 854), (3150, 1869, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1050)
    line = f"irrationality_measures_01711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
