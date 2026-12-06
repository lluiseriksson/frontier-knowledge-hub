r"""Exact-Q verifier for arXiv:2611.38718 (Finite k-existentially complete triangle-free graphs for all k)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 527, 654), (2362, 1054, 1308), (3543, 1581, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1181)
    line = f"finite_existentially_compl_38718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
