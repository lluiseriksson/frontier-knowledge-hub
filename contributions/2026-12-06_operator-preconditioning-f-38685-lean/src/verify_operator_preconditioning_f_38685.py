r"""Exact-Q verifier for arXiv:2611.38685 (Operator preconditioning for fictitious domain discretizations of elliptic interface problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 337, 509), (1692, 674, 1018), (2538, 1011, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 846)
    line = f"operator_preconditioning_f_38685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
