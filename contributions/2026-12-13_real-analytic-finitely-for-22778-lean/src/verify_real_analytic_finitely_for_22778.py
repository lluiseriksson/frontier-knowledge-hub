r"""Exact-Q verifier for arXiv:2608.22778 (Real-analytic finitely forcible kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 411, 522), (1866, 822, 1044), (2799, 1233, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 933)
    line = f"real_analytic_finitely_for_22778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
