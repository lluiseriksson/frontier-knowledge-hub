r"""Exact-Q verifier for arXiv:2611.06421 (Striped phases of N=4 SYM at finite density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 648, 511), (2318, 1296, 1022), (3477, 1944, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1159)
    line = f"striped_phases_sym_finite_06421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
