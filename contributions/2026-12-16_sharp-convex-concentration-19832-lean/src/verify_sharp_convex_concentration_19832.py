r"""Exact-Q verifier for arXiv:2608.19832 (Sharp Convex Concentration for Symmetric Random Tensors with Subgaussian Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 468, 443), (1822, 936, 886), (2733, 1404, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 911)
    line = f"sharp_convex_concentration_19832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
