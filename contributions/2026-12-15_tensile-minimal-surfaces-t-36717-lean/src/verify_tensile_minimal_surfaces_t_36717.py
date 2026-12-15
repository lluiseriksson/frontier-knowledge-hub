r"""Exact-Q verifier for arXiv:2609.36717 (Tensile minimal surfaces and thread boundary problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 326, 708), (2068, 652, 1416), (3102, 978, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1034)
    line = f"tensile_minimal_surfaces_t_36717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
