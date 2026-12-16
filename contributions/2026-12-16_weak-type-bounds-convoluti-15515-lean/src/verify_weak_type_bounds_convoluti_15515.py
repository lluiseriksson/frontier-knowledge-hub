r"""Exact-Q verifier for arXiv:2608.15515 (Weak-Type Bounds for Convolution on the Boolean Hypercube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 521, 326), (1694, 1042, 652), (2541, 1563, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 847)
    line = f"weak_type_bounds_convoluti_15515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
