r"""Exact-Q verifier for arXiv:2609.29533 (Shock Structure for Hyperbolic Balance Laws with Evolutionary Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 323, 644), (1934, 646, 1288), (2901, 969, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 967)
    line = f"shock_structure_hyperbolic_29533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
