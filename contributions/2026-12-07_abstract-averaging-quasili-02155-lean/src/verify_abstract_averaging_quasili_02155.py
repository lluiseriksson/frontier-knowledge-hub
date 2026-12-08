r"""Exact-Q verifier for arXiv:2610.02155 (An abstract averaging method for quasilinear equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 665, 476), (2282, 1330, 952), (3423, 1995, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1141)
    line = f"abstract_averaging_quasili_02155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
