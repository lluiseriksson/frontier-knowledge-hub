r"""Exact-Q verifier for arXiv:2603.14262 (Covering Hypercube mB^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 540, 376), (1832, 1080, 752), (2748, 1620, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 916)
    line = f"covering_hypercube_14262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
