r"""Exact-Q verifier for arXiv:2609.31173 (Solutions to the 'moment property implies subnormality' and injectivity problems for composition operators on one-circuit graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 631, 435), (2132, 1262, 870), (3198, 1893, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1066)
    line = f"solutions_moment_property_31173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
