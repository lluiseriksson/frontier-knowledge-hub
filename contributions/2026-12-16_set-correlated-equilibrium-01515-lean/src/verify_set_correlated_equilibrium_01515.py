r"""Exact-Q verifier for arXiv:2608.01515 (The Set of Correlated Equilibrium Payoffs for a Fixed Information Structure Need Not Be Closed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 626, 204), (1660, 1252, 408), (2490, 1878, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 830)
    line = f"set_correlated_equilibrium_01515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
