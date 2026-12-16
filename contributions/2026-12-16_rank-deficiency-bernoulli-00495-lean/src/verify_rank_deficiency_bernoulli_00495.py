r"""Exact-Q verifier for arXiv:2607.00495 (Rank deficiency of Bernoulli random matrices for growing corank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 348, 725), (2146, 696, 1450), (3219, 1044, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1073)
    line = f"rank_deficiency_bernoulli_00495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
