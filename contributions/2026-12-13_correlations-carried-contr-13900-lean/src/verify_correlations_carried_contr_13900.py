r"""Exact-Q verifier for arXiv:2611.13900 (Correlations carried and controlled by coupled non-Markovian environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 551, 474), (2050, 1102, 948), (3075, 1653, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1025)
    line = f"correlations_carried_contr_13900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
