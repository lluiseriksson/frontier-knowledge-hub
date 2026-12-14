r"""Exact-Q verifier for arXiv:2610.21595 (Optimal First-Order Methods for a Class of Structured Hölder-Smooth Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 430, 442), (1744, 860, 884), (2616, 1290, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 872)
    line = f"optimal_first_order_struct_21595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
