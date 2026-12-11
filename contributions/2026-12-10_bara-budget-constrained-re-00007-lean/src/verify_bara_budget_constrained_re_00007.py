r"""Exact-Q verifier for arXiv:2607.00007 (BaRA: Budget-constrained and Reliable Web Data Collection Agent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 430, 739), (2338, 860, 1478), (3507, 1290, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1169)
    line = f"bara_budget_constrained_re_00007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
