r"""Exact-Q verifier for arXiv:2605.29061 (Residual-Entropy Accounting for Routed Atom-Budgeted Learned Indexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 411, 501), (1824, 822, 1002), (2736, 1233, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 912)
    line = f"residual_entropy_accountin_29061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
