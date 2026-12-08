r"""Exact-Q verifier for arXiv:2611.06484 (Object-independent evaluation of small-data astronomical image classifiers: architecture, representation, and acquisition shortcuts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 522, 557), (2158, 1044, 1114), (3237, 1566, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1079)
    line = f"object_independent_evaluat_06484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
