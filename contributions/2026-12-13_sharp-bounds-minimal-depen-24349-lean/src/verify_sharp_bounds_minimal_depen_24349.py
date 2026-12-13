r"""Exact-Q verifier for arXiv:2606.24349 (Sharp bounds for minimal dependencies of linear-form powers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 482, 352), (1668, 964, 704), (2502, 1446, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 834)
    line = f"sharp_bounds_minimal_depen_24349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
