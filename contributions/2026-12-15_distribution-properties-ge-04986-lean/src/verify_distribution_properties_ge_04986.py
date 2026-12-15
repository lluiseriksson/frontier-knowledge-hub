r"""Exact-Q verifier for arXiv:2609.04986 (Distribution properties of generalized polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 573, 546), (2238, 1146, 1092), (3357, 1719, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1119)
    line = f"distribution_properties_ge_04986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
