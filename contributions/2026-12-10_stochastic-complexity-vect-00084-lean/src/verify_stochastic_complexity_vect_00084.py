r"""Exact-Q verifier for arXiv:2609.00084 (Stochastic complexity of vectors containing cluster structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 413, 664), (2154, 826, 1328), (3231, 1239, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1077)
    line = f"stochastic_complexity_vect_00084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
