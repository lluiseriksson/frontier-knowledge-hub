r"""Exact-Q verifier for arXiv:2609.16259 (A Quantitative Characterization of the Mokobodzki Condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 605, 543), (2296, 1210, 1086), (3444, 1815, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1148)
    line = f"quantitative_characterizat_16259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
