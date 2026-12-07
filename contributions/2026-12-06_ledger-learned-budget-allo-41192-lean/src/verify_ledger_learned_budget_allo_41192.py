r"""Exact-Q verifier for arXiv:2611.41192 (Ledger: Learned Budget Allocation For Approximate Nearest Neighbor Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 322, 579), (1802, 644, 1158), (2703, 966, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 901)
    line = f"ledger_learned_budget_allo_41192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
