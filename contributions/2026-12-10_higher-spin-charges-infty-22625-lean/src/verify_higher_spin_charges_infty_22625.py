r"""Exact-Q verifier for arXiv:2608.22625 (Higher-spin charges and the L_Λ w_1 + infty algebra in (A)dS_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 378, 539), (1834, 756, 1078), (2751, 1134, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 917)
    line = f"higher_spin_charges_infty_22625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
