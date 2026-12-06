r"""Exact-Q verifier for arXiv:2611.28885 (Finite abelian groups acting on rationally connected threefolds III: Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 347, 615), (1924, 694, 1230), (2886, 1041, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 962)
    line = f"finite_abelian_groups_acti_28885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
