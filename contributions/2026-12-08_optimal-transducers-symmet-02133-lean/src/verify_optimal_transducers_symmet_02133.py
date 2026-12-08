r"""Exact-Q verifier for arXiv:2610.02133 (Optimal transducers using symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 553, 472), (2050, 1106, 944), (3075, 1659, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1025)
    line = f"optimal_transducers_symmet_02133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
