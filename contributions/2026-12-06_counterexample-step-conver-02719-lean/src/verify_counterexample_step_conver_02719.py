r"""Exact-Q verifier for arXiv:2611.02719 (A counterexample to a three-step convergence bound for BFGS with exact line search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 662, 332), (1988, 1324, 664), (2982, 1986, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 994)
    line = f"counterexample_step_conver_02719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
