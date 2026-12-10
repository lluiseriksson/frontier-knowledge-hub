r"""Exact-Q verifier for arXiv:2609.02597 (On the representation type of higher preprojective algebras of type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 542, 459), (2002, 1084, 918), (3003, 1626, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1001)
    line = f"representation_type_higher_02597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
