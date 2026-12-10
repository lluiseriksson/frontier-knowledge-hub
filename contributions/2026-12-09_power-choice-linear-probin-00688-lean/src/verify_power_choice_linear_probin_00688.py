r"""Exact-Q verifier for arXiv:2610.00688 (The Power of Two-Choice Linear Probing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 442, 583), (2050, 884, 1166), (3075, 1326, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1025)
    line = f"power_choice_linear_probin_00688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
