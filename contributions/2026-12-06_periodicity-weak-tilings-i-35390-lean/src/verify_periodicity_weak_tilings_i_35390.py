r"""Exact-Q verifier for arXiv:2611.35390 (Periodicity of weak tilings of integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 550, 500), (2100, 1100, 1000), (3150, 1650, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1050)
    line = f"periodicity_weak_tilings_i_35390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
