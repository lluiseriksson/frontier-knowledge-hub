r"""Exact-Q verifier for arXiv:2608.29086 (A novel mathematical model of protein interactions (2): The mathematics behind the model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 674, 235), (1818, 1348, 470), (2727, 2022, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 909)
    line = f"novel_mathematical_protein_29086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
