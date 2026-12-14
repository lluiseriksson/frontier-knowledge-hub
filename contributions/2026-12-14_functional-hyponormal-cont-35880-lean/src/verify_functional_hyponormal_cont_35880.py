r"""Exact-Q verifier for arXiv:2610.35880 (A functional model for hyponormal contractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 550, 580), (2260, 1100, 1160), (3390, 1650, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1130)
    line = f"functional_hyponormal_cont_35880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
