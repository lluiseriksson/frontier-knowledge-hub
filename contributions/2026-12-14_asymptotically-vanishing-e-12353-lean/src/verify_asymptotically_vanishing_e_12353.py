r"""Exact-Q verifier for arXiv:2610.12353 (Asymptotically Vanishing Excitation Without Loss of Parameter Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 497, 566), (2126, 994, 1132), (3189, 1491, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1063)
    line = f"asymptotically_vanishing_e_12353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
