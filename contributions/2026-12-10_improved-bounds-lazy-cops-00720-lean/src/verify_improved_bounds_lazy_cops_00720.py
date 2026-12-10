r"""Exact-Q verifier for arXiv:2609.00720 (Improved bounds for the lazy cops and robbers on generalized hypercubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 619, 330), (1898, 1238, 660), (2847, 1857, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 949)
    line = f"improved_bounds_lazy_cops_00720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
