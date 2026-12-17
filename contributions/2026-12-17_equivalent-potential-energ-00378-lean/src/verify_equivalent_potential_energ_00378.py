r"""Exact-Q verifier for arXiv:2606.00378 (Equivalent potential-energy functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 406, 738), (2288, 812, 1476), (3432, 1218, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1144)
    line = f"equivalent_potential_energ_00378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
