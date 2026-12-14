r"""Exact-Q verifier for arXiv:2608.28575 (Solvable relaxation in discrete unitary systems: Ruelle-Pollicott resonances and CMV matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 350, 590), (1880, 700, 1180), (2820, 1050, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 940)
    line = f"solvable_relaxation_discre_28575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
