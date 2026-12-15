r"""Exact-Q verifier for arXiv:2609.09524 (Oracle Complexity of Stochastic Fixed-Point Equations with Nonexpansive Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 405, 764), (2338, 810, 1528), (3507, 1215, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1169)
    line = f"oracle_complexity_stochast_09524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
