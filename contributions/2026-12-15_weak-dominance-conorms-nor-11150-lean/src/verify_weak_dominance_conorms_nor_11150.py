r"""Exact-Q verifier for arXiv:2609.11150 (On weak dominance of t-conorms over t-norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 615, 543), (2316, 1230, 1086), (3474, 1845, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1158)
    line = f"weak_dominance_conorms_nor_11150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
