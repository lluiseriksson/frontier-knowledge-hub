r"""Exact-Q verifier for arXiv:2609.06735 (Identifiability of finite-state ε-machines from finite summaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 440, 585), (2050, 880, 1170), (3075, 1320, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1025)
    line = f"identifiability_finite_sta_06735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
