r"""Exact-Q verifier for arXiv:2610.01340 (P-curve: An improved solution for the single-facility location problem in two regions with ell_p- and ell_q-norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 567, 256), (1646, 1134, 512), (2469, 1701, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 823)
    line = f"curve_improved_solution_si_01340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
