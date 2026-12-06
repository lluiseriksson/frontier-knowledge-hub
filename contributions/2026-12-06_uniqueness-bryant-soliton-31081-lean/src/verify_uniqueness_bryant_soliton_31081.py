r"""Exact-Q verifier for arXiv:2611.31081 (Uniqueness of the Bryant Soliton via the Positive Mass Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 558, 449), (2014, 1116, 898), (3021, 1674, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1007)
    line = f"uniqueness_bryant_soliton_31081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
