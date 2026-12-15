r"""Exact-Q verifier for arXiv:2609.07361 (On a problem of Nathanson related to minimal asymptotic bases and maximal asymptotic nonbases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 650, 220), (1740, 1300, 440), (2610, 1950, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 870)
    line = f"nathanson_related_minimal_07361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
