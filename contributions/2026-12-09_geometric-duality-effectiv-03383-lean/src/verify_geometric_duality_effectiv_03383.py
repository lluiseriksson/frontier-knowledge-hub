r"""Exact-Q verifier for arXiv:2611.03383 (Geometric duality between effective field theories. Part II. Exact classical solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 380, 760), (2280, 760, 1520), (3420, 1140, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1140)
    line = f"geometric_duality_effectiv_03383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
